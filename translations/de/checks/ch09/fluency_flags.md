# Fluency flags, Chapter 9 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, version 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `translations/de/agents/checker_fluency_de.md`, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/spec/termbase_de_book.md` (sections A, B
  with the Chapter 9 rows, F, G, H, I; sections C–E are kinetics, quantum and spectroscopy rows), CLAUDE.md rules 1–3,
  and `translations/de/checks/ch10/fluency_sample_os.md` (OS's pronoun lesson)
- Files read (German first, as they are in the working copy on 2026-11-24, including today's uncommitted edits in
  `ch09_02.tex` and `ch09_03.tex`; English only afterward to confirm meaning): `translations/de/src/ch09_opener.tex`,
  `ch09_01.tex` … `ch09_03.tex`, `ch09_01_practice.tex` … `ch09_03_practice.tex`, `ch09_01_solutions.tex` …
  `ch09_03_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks.
  Each **Now** was checked by script to be an exact substring that occurs exactly once in its file, and the line
  numbers in **Where** were computed from its position. The same script checked that every **Proposed** keeps the
  multiset of `\val`, `\SI`, `\ref`, `\label`, `\term`, `\index` and `\engl` arguments of its **Now** and types no
  digit that its **Now** does not already contain. No two **Now** strings overlap, and all 118 apply in sequence.
- Pronoun rule (OS, 2026-11-24): no proposal leaves a relative pronoun that can point to two nouns or be read as
  subject or object. Several flags exist mainly to remove such a pronoun from the current text (F13, F16, F20,
  F46, F60, F71, F92, F105, F116, F118).
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains, and relative pronouns that can be read two ways;
  (D) calques; (E) English information order; (F) the same stem twice; (G) nominal style.

## Flags

### ch09_01.tex

**F1** · Where: ch09_01.tex:6–7 · Severity: suggestion · Pattern: A
Now:
```tex
Elektroden ablaufen, und ihre Spannung im stromlosen Zustand misst die freie Reaktionsenthalpie,
$\Delta_\mathrm{r}G=-zFE$.}
```
Proposed:
```tex
Elektroden ablaufen. Die Spannung der Zelle im stromlosen Zustand misst die freie Reaktionsenthalpie:
$\Delta_\mathrm{r}G=-zFE$.}
```
Reason: in the key idea "ihre" can point to the reaction or the electrodes, and the formula trails after a comma.

**F2** · Where: ch09_01.tex:10–11 · Severity: suggestion · Pattern: B
Now:
```tex
Lösung sich berühren, gehen Elektronen unmittelbar von Zinkatomen auf Kupferionen über, in der
Reaktion $\mathrm{Zn(s)}+\mathrm{Cu^{2+}(aq)}$ ${}\rightarrow\mathrm{Zn^{2+}(aq)}+\mathrm{Cu(s)}$.
```
Proposed:
```tex
Lösung sich berühren, gehen Elektronen unmittelbar von Zinkatomen auf Kupferionen über; die
Reaktion lautet $\mathrm{Zn(s)}+\mathrm{Cu^{2+}(aq)}$ ${}\rightarrow\mathrm{Zn^{2+}(aq)}+\mathrm{Cu(s)}$.
```
Reason: "…über, in der Reaktion X" hangs the equation after the verb particle.

**F3** · Where: ch09_01.tex:20–21 · Severity: suggestion · Pattern: G
Now:
```tex
Später lieferte sie den Strom für die Signale, die bei den Versuchen zur Verlegung eines Kabels
durch den Atlantik gesendet wurden.
```
Proposed:
```tex
Später lieferte sie den Strom für die Signale, die gesendet wurden, als man versuchte, ein Kabel
durch den Atlantik zu verlegen.
```
Reason: "bei den Versuchen zur Verlegung eines Kabels" is a nominal chain; a verb reads more easily.

**F4** · Where: ch09_01.tex:25–26 · Severity: should-fix · Pattern: A
Now:
```tex
der freien Enthalpie der Reaktion pro Einheit durchgeflossener Ladung, und eine Größe, die in
Abschnitt~\ref{sec-ch05-gibbs} aus Tabellen kam, wird zur Anzeige auf einer Skala.
```
Proposed:
```tex
der freien Enthalpie der Reaktion pro Einheit durchgeflossener Ladung. Eine Größe, die in
Abschnitt~\ref{sec-ch05-gibbs} aus Tabellen kam, wird so zur Anzeige auf einer Skala.
```
Reason: after "Diese Spannung ist die Abnahme …" the reader first takes ", und eine Größe" as a second predicate noun.

**F5** · Where: ch09_01.tex:32–33 · Severity: suggestion · Pattern: B
Now:
```tex
Eine \term{elektrochemische Zelle} besteht aus zwei \opchemterm{Elektroden}\index{Elektrode},
Elektronenleitern wie Metallen, die jeweils mit einem Elektrolyten in Kontakt stehen.
```
Proposed:
```tex
Eine \term{elektrochemische Zelle} besteht aus zwei \opchemterm{Elektroden}\index{Elektrode}, die
jeweils mit einem Elektrolyten in Kontakt stehen; Elektroden sind Elektronenleiter wie Metalle.
```
Reason: the dative apposition puts "Metallen" between "Elektroden" and their relative clause, so "die" can point to either.

**F6** · Where: ch09_01.tex:36 · Severity: suggestion · Pattern: B
Now:
```tex
und Ladung ausgeglichen sind, mit dem Elektron $\mathrm{e^-}$ als eigener Spezies.
```
Proposed:
```tex
und Ladung ausgeglichen sind; das Elektron $\mathrm{e^-}$ zählt darin als eigene Spezies.
```
Reason: the "mit … als eigener Spezies" tail after the relative clause is an English afterthought.

**F7** · Where: ch09_01.tex:43–44 · Severity: suggestion · Pattern: D
Now:
```tex
die Oxidation abläuft, ist die \term{Anode}, die Elektrode, an der die Reduktion abläuft, die
\term{Kathode}.
```
Proposed:
```tex
die Oxidation abläuft, ist die \term{Anode}; die Elektrode, an der die Reduktion abläuft, ist die
\term{Kathode}.
```
Reason: the English gapping with a bare comma ("…, the one where …, the cathode") reads as an apposition in German.

**F8** · Where: ch09_01.tex:52–55 · Severity: suggestion · Pattern: B
Now:
```tex
    einen Zinkstreifen in Zinksulfatlösung, ZnSO₄(aq); er ist die Anode und der Minuspol, an dem die
    Oxidation abläuft, Zn → Zn²⁺ + 2 e⁻. Das rechte enthält einen Kupferstreifen in
    Kupfersulfatlösung, CuSO₄(aq); er ist die Kathode und der Pluspol, an dem die Reduktion abläuft,
    Cu²⁺ + 2 e⁻ → Cu.
```
Proposed:
```tex
    einen Zinkstreifen in Zinksulfatlösung, ZnSO₄(aq); er ist die Anode und der Minuspol, an dem die
    Oxidation Zn → Zn²⁺ + 2 e⁻ abläuft. Das rechte enthält einen Kupferstreifen in
    Kupfersulfatlösung, CuSO₄(aq); er ist die Kathode und der Pluspol, an dem die Reduktion
    Cu²⁺ + 2 e⁻ → Cu abläuft.
```
Reason: in the long description both half-reactions trail after the verb of the relative clause (§3c).

**F9** · Where: ch09_01.tex:75–77 · Severity: suggestion · Pattern: C
Now:
```tex
Lösung verlässt, nimmt positive Ladung aus ihr heraus. Eine \term{Salzbrücke}, ein Rohr mit einer
konzentrierten Salzlösung, die oft zu einem Gel verfestigt ist, schließt den Stromkreis mit
wandernden Ionen.
```
Proposed:
```tex
Lösung verlässt, nimmt positive Ladung aus ihr heraus. Eine \term{Salzbrücke} schließt den
Stromkreis mit wandernden Ionen; sie ist ein Rohr mit einer konzentrierten Salzlösung, die oft zu
einem Gel verfestigt ist.
```
Reason: a 14-word apposition with its own relative clause separates subject and verb.

**F10** · Where: ch09_01.tex:97–98 · Severity: suggestion · Pattern: A
Now:
```tex
entzieht. Wer die Vorzeichen als Definition lernt, wendet sie auf die falsche Art von Zelle an, und
deshalb definiert dieses Buch Anode und Kathode allein über Oxidation und Reduktion.
```
Proposed:
```tex
entzieht. Wer die Vorzeichen als Definition lernt, wendet sie auf die falsche Art von Zelle an.
Dieses Buch definiert Anode und Kathode deshalb allein über Oxidation und Reduktion.
```
Reason: the conclusion of the paragraph deserves its own sentence rather than an ", und deshalb" tail.

**F11** · Where: ch09_01.tex:109–111 · Severity: should-fix · Pattern: B
Now:
```tex
steht das Metall, an das der Draht angeschlossen ist; die rechte Elektrode wird deshalb in
umgekehrter Reihenfolge geschrieben, mit ihrem Metall zuletzt, im Daniell-Element als
$\mathrm{Cu^{2+}(aq)}\mathrel{|}\mathrm{Cu(s)}$.
```
Proposed:
```tex
steht das Metall, an das der Draht angeschlossen ist; die rechte Elektrode wird deshalb in
umgekehrter Reihenfolge geschrieben, mit ihrem Metall zuletzt. Im Daniell-Element lautet sie
$\mathrm{Cu^{2+}(aq)}\mathrel{|}\mathrm{Cu(s)}$.
```
Reason: two tails (", mit …, im Daniell-Element als …") follow the participle; the example belongs in its own sentence.

**F12** · Where: ch09_01.tex:121 · Severity: suggestion · Pattern: E
Now:
```tex
positiv gegenüber dem Zink, also ist $E>0$ für das obige Schema.
```
Proposed:
```tex
positiv gegenüber dem Zink; für das obige Schema ist also $E>0$.
```
Reason: German puts the known scheme first and the new result last.

**F13** · Where: ch09_01.tex:130 · Severity: should-fix · Pattern: C
Now:
```tex
Elektroden unterscheiden sich in dem Paar von Spezies, das ihre Halbreaktion verknüpft: ein Metall
```
Proposed:
```tex
Elektroden unterscheiden sich darin, welche beiden Spezies in ihrer Halbreaktion verknüpft sind: ein Metall
```
Reason: "das ihre Halbreaktion verknüpft" can be read with "das" as subject or as object (OS's pronoun rule).

**F14** · Where: ch09_01.tex:132–133 · Severity: suggestion · Pattern: B
Now:
```tex
Elements. Wir schreiben jede Halbreaktion im Folgenden als Reduktion, in der Form, in der Tabellen
sie aufführen.
```
Proposed:
```tex
Elements. Im Folgenden schreiben wir jede Halbreaktion als Reduktion, so wie Tabellen sie
aufführen.
```
Reason: "…, in der Form, in der …" is a trailing apposition with a stacked "in der".

**F15** · Where: ch09_01.tex:134–135 · Severity: suggestion · Pattern: B
Now:
```tex
$\mathrm{Zn(s)}\mathrel{|}\mathrm{Zn^{2+}(aq)}$, mit der Halbreaktion
$\mathrm{Zn^{2+}(aq)}+2\,\mathrm{e^-}$ ${}\rightarrow\mathrm{Zn(s)}$. Beide Elektroden des
```
Proposed:
```tex
$\mathrm{Zn(s)}\mathrel{|}\mathrm{Zn^{2+}(aq)}$; die Halbreaktion lautet
$\mathrm{Zn^{2+}(aq)}+2\,\mathrm{e^-}$ ${}\rightarrow\mathrm{Zn(s)}$. Beide Elektroden des
```
Reason: "etwa X, mit der Halbreaktion Y" chains two formulas as tails of one noun phrase.

**F16** · Where: ch09_01.tex:173–175 · Severity: should-fix · Pattern: B
Now:
```tex
wobei $\Delta_\mathrm{r}G$ die freie Reaktionsenthalpie aus Abschnitt~\ref{sec-ch08-constant} ist,
die Änderung der freien Enthalpie pro Mol Formelumsatz bei der Zusammensetzung, die die Zelle gerade
hat.
```
Proposed:
```tex
wobei $\Delta_\mathrm{r}G$ die freie Reaktionsenthalpie aus Abschnitt~\ref{sec-ch08-constant} ist,
also die Änderung der freien Enthalpie pro Mol Formelumsatz bei der momentanen Zusammensetzung der
Zelle.
```
Reason: the apposition after "ist" reads as a new subject, and "die die Zelle gerade hat" can be read either way.

**F17** · Where: ch09_01.tex:185–186 · Severity: suggestion · Pattern: B
Now:
```tex
entspricht $\Delta_\mathrm{r}G=-\SI{\val{s91-G1V}}{\kilo\joule\per\mole}$, der Größenordnung der
freien Reaktionsenthalpien in Abschnitt~\ref{sec-ch05-gibbs}.
```
Proposed:
```tex
entspricht $\Delta_\mathrm{r}G=-\SI{\val{s91-G1V}}{\kilo\joule\per\mole}$; das ist die Größenordnung
der freien Reaktionsenthalpien in Abschnitt~\ref{sec-ch05-gibbs}.
```
Reason: the dative apposition after the value ("…, der Größenordnung") is an English trailing apposition.

**F18** · Where: ch09_01.tex:190–191 · Severity: suggestion · Pattern: C
Now:
```tex
Wir nehmen eine Zelle bei konstanter Temperatur und konstantem Druck an, deren Zellreaktion, wie sie
formuliert ist, eine bestimmte Zahl $z$ von Elektronen überträgt.
```
Proposed:
```tex
Wir betrachten bei konstanter Temperatur und konstantem Druck eine Zelle, deren Zellreaktion, wie sie
formuliert ist, eine bestimmte Zahl $z$ von Elektronen überträgt.
```
Reason: "deren" stands after the particle "an", next to "Temperatur" rather than "Zelle".

**F19** · Where: ch09_01.tex:209–211 · Severity: suggestion · Pattern: C
Now:
```tex
Formelumsatz bei der gegebenen Zusammensetzung ist. Die reversible Gleichheit von
Gl.~\ref{eq-ch05-gib-wnonexp}, für diesen infinitesimalen Schritt als
$\dbar w_\mathrm{nvol}=\mathrm{d}G$ geschrieben, lautet dann
```
Proposed:
```tex
Formelumsatz bei der gegebenen Zusammensetzung ist. Schreiben wir die reversible Gleichheit von
Gl.~\ref{eq-ch05-gib-wnonexp} für diesen infinitesimalen Schritt als
$\dbar w_\mathrm{nvol}=\mathrm{d}G$, so lautet sie
```
Reason: a participle insertion with a formula separates subject and verb.

**F20** · Where: ch09_01.tex:229–230 · Severity: suggestion · Pattern: B
Now:
```tex
Die Größe einer Zellspannung beurteilt man am besten im Vergleich mit $RT/F$, der Spannung, die $RT$
pro Mol Formelumsatz mit $z=1$ entspricht; bei \SI{\val{s91-T}}{\kelvin} beträgt sie
```
Proposed:
```tex
Wie groß eine Zellspannung ist, beurteilt man am besten im Vergleich mit $RT/F$. Das ist die
Spannung, die einer Energie $RT$ pro Mol Formelumsatz mit $z=1$ entspricht; bei \SI{\val{s91-T}}{\kelvin} beträgt sie
```
Reason: in "der Spannung, die $RT$ … entspricht" either noun can be subject; "einer Energie" fixes the dative.

**F21** · Where: ch09_01.tex:231–233 · Severity: should-fix · Pattern: A
Now:
```tex
\SI{\val{s91-RTF}}{\milli\volt}. Eine Zellspannung von etwa einem Volt ist ein Vielfaches davon, die
Zusammensetzung einer solchen Zelle liegt also fern vom Gleichgewicht, mit einem
$\Delta_\mathrm{r}G$, das um viele $RT$ unter null liegt.
```
Proposed:
```tex
\SI{\val{s91-RTF}}{\milli\volt}. Eine Zellspannung von etwa einem Volt ist ein Vielfaches davon. Die
Zusammensetzung einer solchen Zelle ist also fern vom Gleichgewicht; ihr
$\Delta_\mathrm{r}G$ liegt um viele $RT$ unter null.
```
Reason: comma splice plus a "mit einem …, das …" tail; "liegt … liegt" in one sentence.

**F22** · Where: ch09_01.tex:252–256 · Severity: should-fix · Pattern: G
Now:
```tex
Gesucht ist die Standardzellspannung des Daniell-Elements,
$\mathrm{Zn(s)}\mathrel{|}\mathrm{Zn^{2+}(aq)}$
${}\mathrel{\|}\mathrm{Cu^{2+}(aq)}\mathrel{|}\mathrm{Cu(s)}$, bei
\SI{\val{s91-T}}{\kelvin} aus Bildungsgrößen und ihr Vergleich mit der tabellierten
Standardzellspannung von \SI{\val{s91-dn-Emeas}}{\volt}.
```
Proposed:
```tex
Aus Bildungsgrößen ist die Standardzellspannung des Daniell-Elements,
$\mathrm{Zn(s)}\mathrel{|}\mathrm{Zn^{2+}(aq)}$
${}\mathrel{\|}\mathrm{Cu^{2+}(aq)}\mathrel{|}\mathrm{Cu(s)}$, bei
\SI{\val{s91-T}}{\kelvin} zu berechnen und mit der tabellierten
Standardzellspannung von \SI{\val{s91-dn-Emeas}}{\volt} zu vergleichen.
```
Reason: "Gesucht ist … aus Bildungsgrößen und ihr Vergleich" joins a quantity and a nominalized action as one subject.

**F23** · Where: ch09_01.tex:325–327 · Severity: suggestion · Pattern: B
Now:
```tex
Zelle keine Ladung ansammelt und keine verbraucht wird. Die Ladung, die pro Mol Zink fließt,
$2F=\SI{\val{s91-dn-2F}}{\coulomb\per\mole}$ oder
\SI{\val{s91-dn-qg}}{\coulomb\per\gram}, ist dadurch festgelegt, wie viel Zink reagiert.
```
Proposed:
```tex
Zelle keine Ladung ansammelt und keine verbraucht wird. Die Ladung, die pro Mol Zink fließt, ist
dadurch festgelegt, wie viel Zink reagiert; sie beträgt $2F=\SI{\val{s91-dn-2F}}{\coulomb\per\mole}$ oder
\SI{\val{s91-dn-qg}}{\coulomb\per\gram}.
```
Reason: two values in commas stand between subject and verb.

**F24** · Where: ch09_01.tex:339–341 · Severity: should-fix · Pattern: A
Now:
```tex
verrichtete elektrische Arbeit mindestens dieses $\Delta_\mathrm{r}G$ betragen. Die Quelle verrichtet
an der Zelle pro Mol Formelumsatz eine Arbeit, die gleich dem Produkt aus $zF$ und ihrer Spannung ist, und die kleinste
Spannung, die eine Elektrolyse antreiben kann, beträgt daher $\Delta_\mathrm{r}G/(zF)$ für die
```
Proposed:
```tex
verrichtete elektrische Arbeit mindestens dieses $\Delta_\mathrm{r}G$ betragen. Die Quelle verrichtet
an der Zelle pro Mol Formelumsatz eine Arbeit gleich dem Produkt aus $zF$ und ihrer eigenen Spannung. Die kleinste
Spannung, die eine Elektrolyse antreiben kann, beträgt daher $\Delta_\mathrm{r}G/(zF)$ für die
```
Reason: "ihrer Spannung" can be the cell's or the source's, and ", und die kleinste Spannung" first reads as part of the product.

**F25** · Where: ch09_01.tex:343–344 · Severity: suggestion · Pattern: C
Now:
```tex
der Vorwärtsrichtung. Jede Spannung über dieses Minimum hinaus verrichtet Arbeit, die die Produkte
nicht speichern, und diese Arbeit wird als Wärme dissipiert, wie es die Ungleichung von
```
Proposed:
```tex
der Vorwärtsrichtung. Jede Spannung über dieses Minimum hinaus verrichtet Arbeit, die nicht in den
Produkten gespeichert wird; diese Arbeit wird als Wärme dissipiert, wie es die Ungleichung von
```
Reason: "die die Produkte" (OS, P3).

**F26** · Where: ch09_01.tex:351 · Severity: suggestion · Pattern: D
Now:
```tex
galvanische Zelle oder als Elektrolysezelle, und allein die äußere Spannung entscheidet, als welche.
```
Proposed:
```tex
galvanische Zelle oder als Elektrolysezelle; welche der beiden Rollen sie übernehmen, entscheidet allein die äußere Spannung.
```
Reason: "entscheidet, als welche" renders "decides which"; the elliptic question has no German counterpart.

**F27** · Where: ch09_01.tex:354–356 · Severity: suggestion · Pattern: B
Now:
```tex
Ladung $zF$ durch die Zelle. Eine gegebene Ladung, die durch den Stromkreis fließt, lässt die Reaktion
deshalb um diese Ladung, geteilt durch $zF$, fortschreiten, und die doppelte Ladung ergibt doppelt so
viel Produkt.
```
Proposed:
```tex
Ladung $zF$ durch die Zelle. Fließt eine gegebene Ladung durch den Stromkreis, so schreitet die Reaktion
deshalb um den Quotienten aus dieser Ladung und $zF$ fort, und die doppelte Ladung ergibt doppelt so
viel Produkt.
```
Reason: ", geteilt durch $zF$," strands "fortschreiten" between commas.

**F28** · Where: ch09_01.tex:363–366 · Severity: should-fix · Pattern: B
Now:
```tex
Primäraluminium wird durch Elektrolyse von Aluminiumoxid gewonnen, das in geschmolzenem Kryolith
gelöst ist, mit Kohlenstoffanoden, die zu Kohlenstoffdioxid verbrennen,
$2\,\mathrm{Al_2O_3(s)}+3\,\mathrm{C(s)}$ ${}\rightarrow4\,\mathrm{Al(l)}+3\,\mathrm{CO_2(g)}$,
mit $z=12$.
```
Proposed:
```tex
Primäraluminium wird durch Elektrolyse von Aluminiumoxid gewonnen, das in geschmolzenem Kryolith
gelöst ist. Die Anoden aus Kohlenstoff verbrennen dabei zu Kohlenstoffdioxid; die Reaktion
$2\,\mathrm{Al_2O_3(s)}+3\,\mathrm{C(s)}$ ${}\rightarrow4\,\mathrm{Al(l)}+3\,\mathrm{CO_2(g)}$
hat $z=12$.
```
Reason: relative clause, "mit"-phrase, second relative clause, equation and "mit $z$" all trail after "gewonnen".

**F29** · Where: ch09_01.tex:369–371 · Severity: suggestion · Pattern: B
Now:
```tex
beträgt dann $\Delta_\mathrm{r}G^\circ/(12F)=\SI{\val{s91-al-Emin}}{\volt}$, dieselben
\SI{\val{s91-al-Edoe}}{\volt}, die eine Energieanalyse der US-Industrie als theoretisches Minimum
berechnet.
```
Proposed:
```tex
beträgt dann $\Delta_\mathrm{r}G^\circ/(12F)=\SI{\val{s91-al-Emin}}{\volt}$. Dieselben
\SI{\val{s91-al-Edoe}}{\volt} berechnet eine Energieanalyse der US-Industrie als theoretisches Minimum.
```
Reason: a second value as a trailing apposition with its own relative clause.

**F30** · Where: ch09_01.tex:388–390 · Severity: should-fix · Pattern: B
Now:
```tex
aufnimmt. Das Bad erhält daher etwa \SI{\val{s91-al-heat}}{\mega\joule} Wärme pro Kilogramm, die
elektrische Energie abzüglich $\Delta_\mathrm{r}H^\circ$, und diese Wärme hält den Kryolith ohne Ofen
flüssig.
```
Proposed:
```tex
aufnimmt. Das Bad erhält daher etwa \SI{\val{s91-al-heat}}{\mega\joule} Wärme pro Kilogramm (die
elektrische Energie abzüglich $\Delta_\mathrm{r}H^\circ$). Diese Wärme hält den Kryolith ohne Ofen
flüssig.
```
Reason: "Kilogramm, die elektrische Energie …" first reads as a relative clause beginning with "die".

### ch09_01_practice.tex

**F31** · Where: ch09_01_practice.tex:9–10 · Severity: suggestion · Pattern: B
Now:
```tex
\practiceitem{prc-ch09-cel-zncl}{Eine Zelle wird aus einer Zinkelektrode und einer Chlorelektrode
aufgebaut, $\mathrm{Zn(s)}\mathrel{|}\mathrm{Zn^{2+}(aq)}$
```
Proposed:
```tex
\practiceitem{prc-ch09-cel-zncl}{Eine Zelle wird aus einer Zinkelektrode und einer Chlorelektrode
aufgebaut; das Zellschema lautet $\mathrm{Zn(s)}\mathrel{|}\mathrm{Zn^{2+}(aq)}$
```
Reason: the cell diagram trails after the participle with nothing to attach to.

**F32** · Where: ch09_01_practice.tex:27–28 · Severity: suggestion · Pattern: E
Now:
```tex
Kupfersulfatlösung ab. Durch eine Raffinationszelle im Labor fließe ein Strom von \SI{\val{s91-e3-I}}{\ampere}, und zwar \SI{\val{s91-e3-h}}{\hour} lang, bei einer Zellspannung von
\SI{\val{s91-e3-V}}{\volt}.
```
Proposed:
```tex
Kupfersulfatlösung ab. Durch eine Raffinationszelle im Labor fließe \SI{\val{s91-e3-h}}{\hour} lang ein Strom von \SI{\val{s91-e3-I}}{\ampere}; die Zellspannung betrage
\SI{\val{s91-e3-V}}{\volt}.
```
Reason: duration and voltage are tacked on after the subject in English order.

**F33** · Where: ch09_01_practice.tex:49–50 · Severity: suggestion · Pattern: B
Now:
```tex
Berechnen Sie sie bei \SI{\val{s91-e6-T}}{\kelvin}, der Temperatur der Aluminiumhütte im Text, mit
$R=\SI{\val{s91-R}}{\joule\per\kelvin\per\mole}$, und vergleichen Sie sie mit dem im Text
```
Proposed:
```tex
Berechnen Sie sie mit $R=\SI{\val{s91-R}}{\joule\per\kelvin\per\mole}$ bei \SI{\val{s91-e6-T}}{\kelvin},
der Temperatur der Aluminiumhütte im Text, und vergleichen Sie sie mit dem im Text
```
Reason: the given value trails after the apposition; the data come first, the explanation of the temperature last.

**F34** · Where: ch09_01_practice.tex:59–61 · Severity: suggestion · Pattern: E
Now:
```tex
\SI{\val{s91-T}}{\kelvin} mit jeder Spezies in ihrem Standardzustand ab, einmal in einem Becherglas,
in dem Zink in Kupfersulfatlösung taucht, und einmal in einem Daniell-Element, das reversibel
arbeitet.
```
Proposed:
```tex
\SI{\val{s91-T}}{\kelvin} mit jeder Spezies in ihrem Standardzustand ab: einmal in einem Becherglas,
in dem Zink in Kupfersulfatlösung taucht, und einmal in einem reversibel arbeitenden
Daniell-Element.
```
Reason: the two cases trail after the verb particle "ab"; a colon announces them.

### ch09_01_solutions.tex

**F35** · Where: ch09_01_solutions.tex:5–6 · Severity: suggestion · Pattern: B
Now:
```tex
zwischen Vorwärts- und Rückwärtslauf; sie arbeitet also reversibel, und ihre elektrische Arbeit pro
Mol Formelumsatz ist die größte, die die Reaktion liefern kann, $-\Delta_\mathrm{r}G=zFE$.
```
Proposed:
```tex
zwischen Vorwärts- und Rückwärtslauf; sie arbeitet also reversibel. Ihre elektrische Arbeit pro
Mol Formelumsatz, $-\Delta_\mathrm{r}G=zFE$, ist die größte, die die Reaktion liefern kann.
```
Reason: the formula names the work but trails after the relative clause (§3c).

**F36** · Where: ch09_01_solutions.tex:56 · Severity: should-fix · Pattern: B
Now:
```tex
Die Oxidation läuft am Minuspol ab, der die Anode ist, und die Reduktion am Pluspol, der Kathode.
```
Proposed:
```tex
Der Minuspol ist die Anode, an der die Oxidation abläuft; der Pluspol ist die Kathode, an der die Reduktion abläuft.
```
Reason: "am Pluspol, der Kathode" reads as a genitive ("the positive terminal of the cathode").

**F37** · Where: ch09_01_solutions.tex:67–68 · Severity: suggestion · Pattern: E
Now:
```tex
angegebenen \SI{\val{s91-RTF}}{\milli\volt} bei \SI{\val{s91-T}}{\kelvin}, im Verhältnis der
Temperaturen.
```
Proposed:
```tex
angegebenen \SI{\val{s91-RTF}}{\milli\volt} bei \SI{\val{s91-T}}{\kelvin}; der Faktor ist das
Verhältnis der Temperaturen.
```
Reason: the verbless tail "im Verhältnis der Temperaturen" leaves open what it qualifies.

### ch09_02.tex

**F38** · Where: ch09_02.tex:5–6 · Severity: should-fix · Pattern: A
Now:
```tex
jeder Redoxreaktion, die sich aus ihren Zeilen bilden lässt, und die Nernst-Gleichung überträgt sie
auf jede Zusammensetzung.}
```
Proposed:
```tex
jeder Redoxreaktion, die sich aus ihren Zeilen bilden lässt. Die Nernst-Gleichung überträgt diese
Größe auf jede Zusammensetzung.}
```
Reason: "sie" can point to the table, the standard reaction Gibbs energy or the redox reaction.

**F39** · Where: ch09_02.tex:13–14 · Severity: suggestion · Pattern: E
Now:
```tex
Zusammensetzung an. Über einen Temperaturbereich gemessen, liefern dieselben Potentiale außerdem
Reaktionsentropien und -enthalpien, ohne Kalorimeter.
```
Proposed:
```tex
Zusammensetzung an. Über einen Temperaturbereich gemessen, liefern dieselben Potentiale außerdem
ohne Kalorimeter Reaktionsentropien und -enthalpien.
```
Reason: the English afterthought ", ohne Kalorimeter" belongs before the new information.

**F40** · Where: ch09_02.tex:28–30 · Severity: suggestion · Pattern: B
Now:
```tex
der Wasserstoffelektrode links und der Elektrode des Paars rechts, für Kupfer
$\mathrm{Pt(s)}\mathrel{|}\mathrm{H_2(g)}\mathrel{|}\mathrm{H^+(aq)}$
${}\mathrel{\|}\mathrm{Cu^{2+}(aq)}\mathrel{|}\mathrm{Cu(s)}$. Weil nach der Konvention aus
```
Proposed:
```tex
der Wasserstoffelektrode links und der Elektrode des Paars rechts; für Kupfer ist das
$\mathrm{Pt(s)}\mathrel{|}\mathrm{H_2(g)}\mathrel{|}\mathrm{H^+(aq)}$
${}\mathrel{\|}\mathrm{Cu^{2+}(aq)}\mathrel{|}\mathrm{Cu(s)}$. Weil nach der Konvention aus
```
Reason: "…, für Kupfer [Schema]" is a verbless tail after a long definition.

**F41** · Where: ch09_02.tex:31–34 · Severity: should-fix · Pattern: B
Now:
```tex
Abschnitt~\ref{sec-ch09-cells} an der rechten Elektrode die Reduktion abläuft, gehört jedes
Potential zu seinem Redoxpaar, als Reduktion formuliert, hier
$\mathrm{Cu^{2+}(aq)}+2\,\mathrm{e^-}$ ${}\rightarrow\mathrm{Cu(s)}$, und Tabellen nennen diese Werte
oft Standardreduktionspotentiale.
```
Proposed:
```tex
Abschnitt~\ref{sec-ch09-cells} an der rechten Elektrode die Reduktion abläuft, gehört jedes
Potential zu seinem als Reduktion formulierten Redoxpaar, hier
$\mathrm{Cu^{2+}(aq)}+2\,\mathrm{e^-}$ ${}\rightarrow\mathrm{Cu(s)}$. Tabellen nennen diese Werte
oft Standardreduktionspotentiale.
```
Reason: participle tail, "hier"-formula and an ", und Tabellen" main clause in one chain.

**F42** · Where: ch09_02.tex:38–39 · Severity: suggestion · Pattern: C
Now:
```tex
Form die Konvention aus Abschnitt~\ref{sec-ch08-solution}, die $\mathrm{H^+(aq)}$ die freie
Standardbildungsenthalpie null zuweist.
```
Proposed:
```tex
Form die Konvention aus Abschnitt~\ref{sec-ch08-solution}, nach der $\mathrm{H^+(aq)}$ die freie
Standardbildungsenthalpie null hat.
```
Reason: "die $\mathrm{H^+}$ die freie …" stacks two "die" around an article-less formula.

**F43** · Where: ch09_02.tex:47–48 · Severity: suggestion · Pattern: B
Now:
```tex
geteilt durch $zF$, also eine freie Bildungsenthalpie in elektrischen Einheiten; die Zahl der
übertragenen Elektronen, $z$, ist hier gleich der Ladungszahl des Ions.
```
Proposed:
```tex
geteilt durch $zF$, also eine freie Bildungsenthalpie in elektrischen Einheiten; die Zahl $z$ der
übertragenen Elektronen ist hier gleich der Ladungszahl des Ions.
```
Reason: OS's P4 pattern ("dem Umfang $2\pi r$ eines Rings"): the symbol goes right after "die Zahl".

**F44** · Where: ch09_02.tex:51–54 · Severity: suggestion · Pattern: E
Now:
```tex
und Entropien sagen sein Potential voraus. Wir formulieren seine Reaktion gegen die
Wasserstoffelektrode,
$\mathrm{K^+(aq)}+\tfrac12\,\mathrm{H_2(g)}$ ${}\rightarrow\mathrm{K(s)}+\mathrm{H^+(aq)}$, damit die
Ladungen ausgeglichen sind und die Werte für $\mathrm{H^+(aq)}$ null sind.
```
Proposed:
```tex
und Entropien sagen sein Potential voraus. Damit die Ladungen ausgeglichen sind und die Werte für
$\mathrm{H^+(aq)}$ null sind, formulieren wir seine Reaktion gegen die Wasserstoffelektrode:
$\mathrm{K^+(aq)}+\tfrac12\,\mathrm{H_2(g)}$ ${}\rightarrow\mathrm{K(s)}+\mathrm{H^+(aq)}$.
```
Reason: the equation sits between the main clause and its purpose clause; with the purpose first it can close the sentence.

**F45** · Where: ch09_02.tex:83–84 · Severity: should-fix · Pattern: B
Now:
```tex
Standardreaktionsenthalpie $-zFE^\circ$ ihrer Zelle gegen die Wasserstoffelektrode zuordnen, eine
Differenz, die gegen diese Elektrode gebildet ist.
```
Proposed:
```tex
Standardreaktionsenthalpie $-zFE^\circ$ ihrer Zelle gegen die Wasserstoffelektrode zuordnen. Diese
freie Enthalpie ist eine Differenz gegenüber der Wasserstoffelektrode.
```
Reason: ", eine Differenz, die" is the trailing apposition the role file names.

**F46** · Where: ch09_02.tex:108–109 · Severity: should-fix · Pattern: C
Now:
```tex
oxidierte Form, die leicht Elektronen aufnimmt, am stärksten das Fluor. Ein Paar weit unten
hat eine reduzierte Form, die sie leicht abgibt, am stärksten Lithium und Kalium.
```
Proposed:
```tex
oxidierte Form, die leicht Elektronen aufnimmt, am stärksten beim Fluor. Ein Paar weit unten
hat eine reduzierte Form, die leicht Elektronen abgibt, am stärksten bei Lithium und Kalium.
```
Reason: in "die sie leicht abgibt" either pronoun can be the subject; the nominative tails "am stärksten das Fluor" read as new subjects.

**F47** · Where: ch09_02.tex:146 · Severity: suggestion · Pattern: B
Now:
```tex
  \val{s92-atm-lo}--\SI{\val{s92-atm-hi}}{\milli\volt} tiefer, weniger als eine halbe Einheit der
```
Proposed:
```tex
  \val{s92-atm-lo}--\SI{\val{s92-atm-hi}}{\milli\volt} tiefer; das ist weniger als eine halbe Einheit der
```
Reason: verbless trailing apposition after the value in the table note.

**F48** · Where: ch09_02.tex:150–151 · Severity: suggestion · Pattern: D
Now:
```tex
Das Wasserstoff-Redoxpaar teilt die Metalle in solche, die sich in Säure lösen, und solche, die es nicht
tun.
```
Proposed:
```tex
Das Wasserstoff-Redoxpaar teilt die Metalle in solche, die sich in Säure lösen, und solche, die sich nicht
lösen.
```
Reason: "die es nicht tun" renders "those that do not".

**F49** · Where: ch09_02.tex:184–185 · Severity: suggestion · Pattern: B
Now:
```tex
hier $[1\times\val{s92-E-Fe32}+2\times(\val{s92-E-Fe2})]/3$~V, den nach der Zahl ihrer Elektronen
gewichteten Mittelwert der beiden Potentiale.
```
Proposed:
```tex
hier $[1\times\val{s92-E-Fe32}+2\times(\val{s92-E-Fe2})]/3$~V. Das ist der nach der Zahl ihrer Elektronen
gewichtete Mittelwert der beiden Potentiale.
```
Reason: the accusative apposition after the value has no visible governing verb.

**F50** · Where: ch09_02.tex:199–200 · Severity: suggestion · Pattern: G
Now:
```tex
$-zFE=-zFE^\circ+RT\ln Q$, und Division jedes Terms durch $-zF$, die das Pluszeichen des letzten
Terms in ein Minuszeichen verwandelt, ergibt die \term{Nernst-Gleichung},
```
Proposed:
```tex
$-zFE=-zFE^\circ+RT\ln Q$. Teilen wir jeden Term durch $-zF$, so wird das Pluszeichen des letzten
Terms zu einem Minuszeichen, und wir erhalten die \term{Nernst-Gleichung},
```
Reason: a nominal subject ("Division") with an inserted relative clause before the verb (stil_de §3a).

**F51** · Where: ch09_02.tex:221–222 · Severity: suggestion · Pattern: B
Now:
```tex
${}=(RT\ln10/(zF))\log_{10}Q$. Bei \SI{\val{s92-T}}{\kelvin} beträgt der Faktor $RT\ln10/F$, die
Nernst-Steigung, \SI{\val{s92-slope}}{\milli\volt}, und jede Änderung von $Q$ um den Faktor zehn
```
Proposed:
```tex
${}=(RT\ln10/(zF))\log_{10}Q$. Der Faktor $RT\ln10/F$ heißt Nernst-Steigung; bei
\SI{\val{s92-T}}{\kelvin} beträgt er \SI{\val{s92-slope}}{\milli\volt}, und jede Änderung von $Q$ um den Faktor zehn
```
Reason: formula, name and value follow one another separated only by commas.

**F52** · Where: ch09_02.tex:244–245 · Severity: suggestion · Pattern: A
Now:
```tex
Gesättigte Kaliumchloridlösung hat eine Molalität von \SI{\val{s92-ref-b}}{\mole\per\kilo\gram} mit
$\gamma_\pm=\val{s92-ref-g}$, und mit $\gamma_\pm$ als Ersatz für den Koeffizienten des Chloridions
```
Proposed:
```tex
Gesättigte Kaliumchloridlösung hat eine Molalität von \SI{\val{s92-ref-b}}{\mole\per\kilo\gram} mit
$\gamma_\pm=\val{s92-ref-g}$. Mit $\gamma_\pm$ als Ersatz für den Koeffizienten des Chloridions
```
Reason: ", und mit …" joins a data statement and a calculation and repeats "mit".

**F53** · Where: ch09_02.tex:263–264 · Severity: suggestion · Pattern: B
Now:
```tex
Sinn eine Gleichgewichtskonstante auf logarithmischer Skala. Weil die Exponentialfunktion einer
Summe ein Produkt ist, $\exp(a+b)=\exp(a)\exp(b)$, multipliziert jede Erhöhung von $E^\circ$ um
```
Proposed:
```tex
Sinn eine Gleichgewichtskonstante auf logarithmischer Skala. Weil die Exponentialfunktion einer
Summe ein Produkt ist ($\exp(a+b)=\exp(a)\exp(b)$), multipliziert jede Erhöhung von $E^\circ$ um
```
Reason: the formula between subordinate and main clause reads as the start of the main clause.

**F54** · Where: ch09_02.tex:272–273 · Severity: suggestion · Pattern: C
Now:
```tex
um einige zehn Millivolt verschieben, kehren deshalb bei Redoxpaaren im Abstand von einem Volt selten
die Richtung um, die die Spannungsreihe vorhersagt.
```
Proposed:
```tex
um einige zehn Millivolt verschieben, kehren deshalb bei Redoxpaaren im Abstand von einem Volt die von
der Spannungsreihe vorhergesagte Richtung selten um.
```
Reason: "die die Spannungsreihe" after the particle "um" (OS, P3).

**F55** · Where: ch09_02.tex:274 · Severity: suggestion · Pattern: A
Now:
```tex
lassen sich in beide Richtungen zur Reaktion bringen. Das Redoxpaar Eisen(III)/Eisen(II) und das Silber-Redoxpaar unterscheiden sich um \val{s92-agfe-mV}~mV, und ob Eisen(III) Silber auflöst, hängt davon
```
Proposed:
```tex
lassen sich in beide Richtungen zur Reaktion bringen. Das Redoxpaar Eisen(III)/Eisen(II) und das Silber-Redoxpaar unterscheiden sich um \val{s92-agfe-mV}~mV. Ob Eisen(III) Silber auflöst, hängt davon
```
Reason: the fact and the question it raises are two statements.

**F56** · Where: ch09_02.tex:279–283 · Severity: should-fix · Pattern: D
Now:
```tex
Abschnitt~\ref{sec-ch07-activities} ein. Die Wasserstoff-Silberchlorid-Zelle,
$\mathrm{Pt(s)}\mathrel{|}\mathrm{H_2(g)}\mathrel{|}\mathrm{HCl(aq)}$
${}\mathrel{|}\mathrm{AgCl(s)}\mathrel{|}\mathrm{Ag(s)}$, zeigt, wie; ihre Reaktion,
$\tfrac12\,\mathrm{H_2(g)}+\mathrm{AgCl(s)}$
${}\rightarrow\mathrm{Ag(s)}+\mathrm{H^+(aq)}+\mathrm{Cl^-(aq)}$, überträgt ein Elektron.
```
Proposed:
```tex
Abschnitt~\ref{sec-ch07-activities} ein. Wie das geschieht, zeigt die Wasserstoff-Silberchlorid-Zelle
$\mathrm{Pt(s)}\mathrel{|}\mathrm{H_2(g)}\mathrel{|}\mathrm{HCl(aq)}$
${}\mathrel{|}\mathrm{AgCl(s)}\mathrel{|}\mathrm{Ag(s)}$. Ihre Reaktion
$\tfrac12\,\mathrm{H_2(g)}+\mathrm{AgCl(s)}$
${}\rightarrow\mathrm{Ag(s)}+\mathrm{H^+(aq)}+\mathrm{Cl^-(aq)}$ überträgt ein Elektron.
```
Reason: "zeigt, wie;" renders "shows how;" and is not German.

**F57** · Where: ch09_02.tex:289–290 · Severity: suggestion · Pattern: B
Now:
```tex
Bei $b=\SI{\val{s92-act-b}}{\mole\per\kilo\gram}$ ergibt das Debye-Hückel-Grenzgesetz aus
Abschnitt~\ref{sec-ch07-activities}, mit $A_\mathrm{DH}=\val{s92-A}$, den Wert
```
Proposed:
```tex
Bei $b=\SI{\val{s92-act-b}}{\mole\per\kilo\gram}$ und $A_\mathrm{DH}=\val{s92-A}$ ergibt das Debye-Hückel-Grenzgesetz aus
Abschnitt~\ref{sec-ch07-activities} den Wert
```
Reason: the inserted ", mit $A_\mathrm{DH}$," separates verb and object.

**F58** · Where: ch09_02.tex:301–303 · Severity: suggestion · Pattern: B
Now:
```tex
Ein lösliches Kupfer(I)-Salz wie Kupfer(I)-sulfat ergibt in Wasser gelöst $\mathrm{Cu^+(aq)}$, das
disproportionieren könnte,
$2\,\mathrm{Cu^+(aq)}$ ${}\rightarrow\mathrm{Cu^{2+}(aq)}+\mathrm{Cu(s)}$.
```
Proposed:
```tex
Ein lösliches Kupfer(I)-Salz wie Kupfer(I)-sulfat ergibt in Wasser gelöst $\mathrm{Cu^+(aq)}$, das
nach $2\,\mathrm{Cu^+(aq)}$ ${}\rightarrow\mathrm{Cu^{2+}(aq)}+\mathrm{Cu(s)}$ disproportionieren könnte.
```
Reason: the equation trails after the final verb of the relative clause.

**F59** · Where: ch09_02.tex:309–312 · Severity: suggestion · Pattern: E
Now:
```tex
\step{Vorgehen} Die Reaktion als Zelle formulieren, mit
$\mathrm{Cu^+(aq)}+\mathrm{e^-}$ ${}\rightarrow\mathrm{Cu(s)}$ rechts und
$\mathrm{Cu^{2+}(aq)}+\mathrm{e^-}$ ${}\rightarrow\mathrm{Cu^+(aq)}$ links, rückwärts betrieben als
die Oxidation $\mathrm{Cu^+(aq)}\rightarrow\mathrm{Cu^{2+}(aq)}+\mathrm{e^-}$, sodass $z=1$ ist.
```
Proposed:
```tex
\step{Vorgehen} Die Reaktion als Zelle formulieren, mit
$\mathrm{Cu^+(aq)}+\mathrm{e^-}$ ${}\rightarrow\mathrm{Cu(s)}$ rechts und
$\mathrm{Cu^{2+}(aq)}+\mathrm{e^-}$ ${}\rightarrow\mathrm{Cu^+(aq)}$ links; die linke Halbreaktion läuft rückwärts
als Oxidation $\mathrm{Cu^+(aq)}\rightarrow\mathrm{Cu^{2+}(aq)}+\mathrm{e^-}$ ab, sodass $z=1$ ist.
```
Reason: "rückwärts betrieben" has no noun to attach to; the reader cannot tell what runs backward.

**F60** · Where: ch09_02.tex:374–376 · Severity: should-fix · Pattern: C
Now:
```tex
Die Kalibrierung legt die Konstante fest, braucht aber Lösungen bekannten pH-Werts, und der pH-Wert
ist über die Aktivität eines einzelnen Ions definiert, die keine Messung für sich erfasst
(Abschnitt~\ref{sec-ch07-activities}).
```
Proposed:
```tex
Die Kalibrierung legt die Konstante fest, braucht aber Lösungen bekannten pH-Werts. Der pH-Wert
ist über die Aktivität eines einzelnen Ions definiert, die sich mit keiner Messung für sich erfassen lässt
(Abschnitt~\ref{sec-ch07-activities}).
```
Reason: in "die keine Messung für sich erfasst" the relative pronoun can be subject or object.

**F61** · Where: ch09_02.tex:391–392 · Severity: suggestion · Pattern: F
Now:
```tex
es ändert sich also bei jeder Änderung der Ionenaktivität um den Faktor zehn um
$RT\ln10/(z_\mathrm{J}F)$.
```
Proposed:
```tex
es verschiebt sich also um $RT\ln10/(z_\mathrm{J}F)$, wenn sich die Ionenaktivität um den Faktor
zehn ändert.
```
Reason: "ändert sich … Änderung" and "um den Faktor zehn um" in one clause.

**F62** · Where: ch09_02.tex:404–406 · Severity: should-fix · Pattern: B
Now:
```tex
Gerät legt eine Gerade durch die beiden Punkte, und ihre Steigung,
$\SI{\val{s92-ip-dE}}{\milli\volt}/(-\val{s92-ip-dpH})$ ${}=-\SI{\val{s92-ip-slope}}{\milli\volt}$
pro pH-Einheit, hat einen Betrag von \val{s92-ip-pct}\,\% der Nernst-Steigung.
```
Proposed:
```tex
Gerät legt eine Gerade durch die beiden Punkte. Ihre Steigung beträgt
$\SI{\val{s92-ip-dE}}{\milli\volt}/(-\val{s92-ip-dpH})$ ${}=-\SI{\val{s92-ip-slope}}{\milli\volt}$
pro pH-Einheit; ihr Betrag ist \val{s92-ip-pct}\,\% der Nernst-Steigung.
```
Reason: a two-line calculation stands in commas between subject and verb.

**F63** · Where: ch09_02.tex:413–414 · Severity: suggestion · Pattern: B
Now:
```tex
die Nernst-Steigung \SI{\val{s92-slope37}}{\milli\volt} beträgt und sich die Puffer selbst
verschoben haben, der Phosphatpuffer auf pH \val{s92-buf-phos37}.
```
Proposed:
```tex
die Nernst-Steigung \SI{\val{s92-slope37}}{\milli\volt} beträgt und sich die Puffer selbst
verschoben haben (der Phosphatpuffer auf pH \val{s92-buf-phos37}).
```
Reason: the elliptic example trails after the verb as a nominative apposition.

**F64** · Where: ch09_02.tex:429–430 · Severity: should-fix · Pattern: E
Now:
```tex
Wir nehmen konstanten Druck und feste Zusammensetzung an, eine Zellreaktion mit fester Gleichung und
damit festem $z$ sowie stromlosen Betrieb, sodass $\Delta_\mathrm{r}G=-zFE$ bei jeder Temperatur
```
Proposed:
```tex
Wir nehmen konstanten Druck, feste Zusammensetzung, eine Zellreaktion mit fester Gleichung und
damit festem $z$ sowie stromlosen Betrieb an, sodass $\Delta_\mathrm{r}G=-zFE$ bei jeder Temperatur
```
Reason: half of the list of assumptions follows the closing particle "an".

**F65** · Where: ch09_02.tex:459–460 · Severity: suggestion · Pattern: B
Now:
```tex
Wasserstoff-Silberchlorid-Zelle, deren Standardzellspannung über den ganzen Messbereich durchweg
abnimmt, nahe Raumtemperatur fast linear.
```
Proposed:
```tex
Wasserstoff-Silberchlorid-Zelle, deren Standardzellspannung über den ganzen Messbereich durchweg
abnimmt, und zwar nahe Raumtemperatur fast linear.
```
Reason: the verbless tail after the relative clause needs a connective.

**F66** · Where: ch09_02.tex:517 · Severity: suggestion · Pattern: B
Now:
```tex
bei konstanter Temperatur), hier \SI{\val{s92-hc-TdS}}{\kilo\joule} pro Mol Silberchlorid.
```
Proposed:
```tex
bei konstanter Temperatur); hier sind das \SI{\val{s92-hc-TdS}}{\kilo\joule} pro Mol Silberchlorid.
```
Reason: the value trails after the verb particle and the parenthesis.

**F67** · Where: ch09_02.tex:519–520 · Severity: suggestion · Pattern: F
Now:
```tex
negativem Koeffizienten erwärmt sich also beim Betrieb, und ihre Spannung sinkt, während sie sich
erwärmt.
```
Proposed:
```tex
negativem Koeffizienten erwärmt sich also beim Betrieb, und ihre Spannung sinkt dabei.
```
Reason: "erwärmt sich … während sie sich erwärmt" repeats the verb in one sentence.

### ch09_02_practice.tex

**F68** · Where: ch09_02_practice.tex:5–6 · Severity: suggestion · Pattern: C
Now:
```tex
Temperatur das Potential null zugewiesen. Erklären Sie, warum diese Wahl keine Zellspannung ändert,
die aus der Tabelle der Standardpotentiale vorhergesagt wird, und warum sie nicht bedeutet, dass eine
```
Proposed:
```tex
Temperatur das Potential null zugewiesen. Erklären Sie, warum diese Wahl keine aus der Tabelle der
Standardpotentiale vorhergesagte Zellspannung ändert und warum sie nicht bedeutet, dass eine
```
Reason: the relative clause is cut off from "Zellspannung" by the verb "ändert".

**F69** · Where: ch09_02_practice.tex:26 · Severity: suggestion · Pattern: D
Now:
```tex
Ergebnis mit der eigenen Zeile der Tabelle für $\mathrm{Cu^{2+}/Cu}$.
```
Proposed:
```tex
Ergebnis mit dem Tabellenwert für $\mathrm{Cu^{2+}/Cu}$.
```
Reason: "der eigenen Zeile der Tabelle" renders "the table's own row".

**F70** · Where: ch09_02_practice.tex:30–31 · Severity: suggestion · Pattern: E
Now:
```tex
Berechnen Sie, mit der Silberionenaktivität als bekannter Größe, das Potential der Silberelektrode
bei \SI{\val{s92-T}}{\kelvin} für $a_\mathrm{Ag^+}=\val{s92-e3-a0}$ und nach zehnfacher und
```
Proposed:
```tex
Die Silberionenaktivität sei bekannt. Berechnen Sie das Potential der Silberelektrode
bei \SI{\val{s92-T}}{\kelvin} für $a_\mathrm{Ag^+}=\val{s92-e3-a0}$ und nach zehnfacher und
```
Reason: the English participle insertion ("taking … as known") between verb and object.

**F71** · Where: ch09_02_practice.tex:35–37 · Severity: should-fix · Pattern: C
Now:
```tex
\practiceitem{prc-ch09-nrn-iodide}{Eisen(III) wird im Labor bestimmt, indem man es Iodid oxidieren
lässt, $2\,\mathrm{Fe^{3+}(aq)}+2\,\mathrm{I^-(aq)}$
${}\rightarrow2\,\mathrm{Fe^{2+}(aq)}+\mathrm{I_2(s)}$, und das gebildete Iod titriert.
```
Proposed:
```tex
\practiceitem{prc-ch09-nrn-iodide}{Eisen(III) wird im Labor bestimmt, indem man damit Iodid oxidiert
($2\,\mathrm{Fe^{3+}(aq)}+2\,\mathrm{I^-(aq)}$
${}\rightarrow2\,\mathrm{Fe^{2+}(aq)}+\mathrm{I_2(s)}$) und das gebildete Iod titriert.
```
Reason: "man es Iodid oxidieren lässt" can be read as "lets iodide oxidize it".

**F72** · Where: ch09_02_practice.tex:48 · Severity: suggestion · Pattern: B
Now:
```tex
vergleichen Sie sie mit der Nernst-Steigung bei dieser Temperatur, \SI{\val{s92-slope37}}{\milli\volt}.
```
Proposed:
```tex
vergleichen Sie sie mit der Nernst-Steigung von \SI{\val{s92-slope37}}{\milli\volt} bei dieser Temperatur.
```
Reason: the value trails as an apposition after "Temperatur" (P4).

**F73** · Where: ch09_02_practice.tex:54 · Severity: should-fix · Pattern: D
Now:
```tex
löst eine gegebene relative Änderung der Aktivität besser auf, und warum?}
```
Proposed:
```tex
erfasst eine gegebene relative Änderung der Aktivität genauer, und warum?}
```
Reason: in an electrochemistry chapter "Welche Elektrode löst … auf" first reads as "dissolves"; "resolves" is meant.

**F74** · Where: ch09_02_practice.tex:70–71 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s92-hc-E}}{\volt}. (a) Bestimmen Sie mit der Nernst-Gleichung für diese Zelle, mit
$2RT/F=\SI{\val{s92-p1-2RTF}}{\volt}$, den mittleren Aktivitätskoeffizienten von HCl bei beiden
```
Proposed:
```tex
\SI{\val{s92-hc-E}}{\volt}. (a) Bestimmen Sie mit der Nernst-Gleichung für diese Zelle und
$2RT/F=\SI{\val{s92-p1-2RTF}}{\volt}$ den mittleren Aktivitätskoeffizienten von HCl bei beiden
```
Reason: "mit …, mit …," stacks two inserted phrases before the object.

### ch09_02_solutions.tex

**F75** · Where: ch09_02_solutions.tex:4–6 · Severity: suggestion · Pattern: B
Now:
```tex
Elektroden, und jede Zellspannung ist eine Differenz zweier Tabelleneinträge, $E^\circ$
${}=E^\circ_\mathrm{rechts}-E^\circ_\mathrm{links}$, in der sich eine zu jedem Eintrag addierte
Konstante weghebt.
```
Proposed:
```tex
Elektroden, und jede Zellspannung ist eine Differenz zweier Tabelleneinträge ($E^\circ$
${}=E^\circ_\mathrm{rechts}-E^\circ_\mathrm{links}$). In dieser Differenz hebt sich eine zu jedem Eintrag addierte
Konstante weg.
```
Reason: "in der" after the formula seems to refer to the formula.

**F76** · Where: ch09_02_solutions.tex:23–24 · Severity: suggestion · Pattern: B
Now:
```tex
Wasserstoffentwicklung lösen. Kupfer, \SI{\val{s92-e2-Cu2}}{\volt}, und Silber,
\SI{\val{s92-e2-Ag}}{\volt}, können es nicht.
```
Proposed:
```tex
Wasserstoffentwicklung lösen. Kupfer (\SI{\val{s92-e2-Cu2}}{\volt}) und Silber
(\SI{\val{s92-e2-Ag}}{\volt}) können das nicht.
```
Reason: comma appositions of values make the list read as four items.

**F77** · Where: ch09_02_solutions.tex:25–26 · Severity: suggestion · Pattern: A
Now:
```tex
die Geschwindigkeit hängt von der Oberfläche ab, etwa von einer schützenden Oxidschicht oder davon,
wie leicht sich Wasserstoff am Metall bildet, und das beschreiben die Potentiale nicht.}
```
Proposed:
```tex
die Geschwindigkeit hängt von der Oberfläche ab, etwa von einer schützenden Oxidschicht oder davon,
wie leicht sich Wasserstoff am Metall bildet. Das beschreiben die Potentiale nicht.}
```
Reason: the closing point is chained with ", und das" after an indirect question.

**F78** · Where: ch09_02_solutions.tex:41–43 · Severity: suggestion · Pattern: A
Now:
```tex
der beiden Potentiale, jedes mit seinem einen Elektron gewichtet,
$(\val{s92-E-Cu21}+\val{s92-E-Cu1})/2$~V ${}=\SI{\val{s92-cc-avg}}{\volt}$, und er stimmt mit den
\SI{\val{s92-E-Cu2}}{\volt} der Tabelle überein.
```
Proposed:
```tex
der beiden Potentiale, jedes mit seinem einen Elektron gewichtet:
$(\val{s92-E-Cu21}+\val{s92-E-Cu1})/2$~V ${}=\SI{\val{s92-cc-avg}}{\volt}$. Er stimmt mit den
\SI{\val{s92-E-Cu2}}{\volt} der Tabelle überein.
```
Reason: participle, calculation and ", und er stimmt" in one chain.

**F79** · Where: ch09_02_solutions.tex:74–76 · Severity: suggestion · Pattern: B
Now:
```tex
${}=-\val{s92-e5-dpH}$ pH-Einheiten, das ist eine Steigung von $\val{s92-e5-dE}/(-\val{s92-e5-dpH})$
${}=-\SI{\val{s92-e5-slope}}{\milli\volt}$ pro pH-Einheit, deren Betrag \val{s92-e5-pct}\,\% der
Nernst-Steigung von \SI{\val{s92-slope37}}{\milli\volt} ausmacht.
```
Proposed:
```tex
${}=-\val{s92-e5-dpH}$ pH-Einheiten. Das ist eine Steigung von $\val{s92-e5-dE}/(-\val{s92-e5-dpH})$
${}=-\SI{\val{s92-e5-slope}}{\milli\volt}$ pro pH-Einheit; ihr Betrag macht \val{s92-e5-pct}\,\% der
Nernst-Steigung von \SI{\val{s92-slope37}}{\milli\volt} aus.
```
Reason: three calculations hang on one sentence through ", das ist" and ", deren".

**F80** · Where: ch09_02_solutions.tex:81–82 · Severity: suggestion · Pattern: F
Now:
```tex
\solution{prc-ch09-nrn-ise}{Das Potential ändert sich bei jeder Änderung der Aktivität um den Faktor
zehn um $RT\ln10/(z_\mathrm{J}F)$, und bei \SI{\val{s92-T}}{\kelvin} ist
```
Proposed:
```tex
\solution{prc-ch09-nrn-ise}{Das Potential verschiebt sich um $RT\ln10/(z_\mathrm{J}F)$, wenn sich die
Aktivität um den Faktor zehn ändert, und bei \SI{\val{s92-T}}{\kelvin} ist
```
Reason: as F61.

**F81** · Where: ch09_02_solutions.tex:131–134 · Severity: suggestion · Pattern: D
Now:
```tex
${}=\SI{\val{s92-p2-dHdt}}{\kilo\joule\per\mole}$. (c) Die beiden Wege stimmen überein, wie sie es
sollen, da beide auf der Steigung zwischen denselben zwei Spannungen beruhen, und sie weichen vom
Wert aus Bildungsenthalpien, \SI{\val{s92-tb-dH}}{\kilo\joule\per\mole}, nur um wenige Zehntel
Kilojoule ab.}
```
Proposed:
```tex
${}=\SI{\val{s92-p2-dHdt}}{\kilo\joule\per\mole}$. (c) Die beiden Wege stimmen erwartungsgemäß überein,
da beide auf der Steigung zwischen denselben zwei Spannungen beruhen. Vom Wert aus Bildungsenthalpien
(\SI{\val{s92-tb-dH}}{\kilo\joule\per\mole}) weichen sie nur um wenige Zehntel Kilojoule ab.}
```
Reason: "wie sie es sollen" renders "as they should"; the value apposition splits "weichen … ab".

### ch09_03.tex

**F82** · Where: ch09_03.tex:9–10 · Severity: suggestion · Pattern: B
Now:
```tex
beruhen alle auf einer einzigen Beziehung. Eine Zellreaktion baut eine Zellspannung $E$ auf, die aus
ihrer freien Reaktionsenthalpie folgt, $\Delta_\mathrm{r}G=-zFE$ (Gl.~\ref{eq-ch09-cel-drg}).
```
Proposed:
```tex
beruhen alle auf einer einzigen Beziehung. Eine Zellreaktion baut eine Zellspannung $E$ auf, die nach
$\Delta_\mathrm{r}G=-zFE$ (Gl.~\ref{eq-ch09-cel-drg}) aus ihrer freien Reaktionsenthalpie folgt.
```
Reason: the relation trails after the relative clause it explains.

**F83** · Where: ch09_03.tex:11–12 · Severity: suggestion · Pattern: B
Now:
```tex
Mol Formelumsatz kann daher höchstens $zFE$ an elektrischer Arbeit liefern, die größte
Nicht-Volumenarbeit, die Abschnitt~\ref{sec-ch05-gibbs} zulässt.
```
Proposed:
```tex
Mol Formelumsatz kann daher höchstens $zFE$ an elektrischer Arbeit liefern; das ist die größte
Nicht-Volumenarbeit, die Abschnitt~\ref{sec-ch05-gibbs} zulässt.
```
Reason: trailing apposition after the verb.

**F84** · Where: ch09_03.tex:19 · Severity: suggestion · Pattern: A
Now:
```tex
eine Membran treten, und ihr Potential ist das Signal, das der Nerv weiterleitet.
```
Proposed:
```tex
eine Membran treten; das Potential der Zelle ist das Signal, das der Nerv weiterleitet.
```
Reason: "ihr" can point to the nerve cell, the "reaction" or the membrane.

**F85** · Where: ch09_03.tex:27–29 · Severity: should-fix · Pattern: B
Now:
```tex
Zusammensetzung zeigt demnach jede Zelle, die auf derselben Reaktion beruht, im stromlosen Zustand
dieselbe Zellspannung (Abschnitt~\ref{sec-ch09-cells}), ihre Leerlaufspannung, ob sie in eine
Armbanduhr passt oder einen Lastwagen startet.
```
Proposed:
```tex
Zusammensetzung zeigt demnach jede Zelle, die auf derselben Reaktion beruht, im stromlosen Zustand
dieselbe Zellspannung (Abschnitt~\ref{sec-ch09-cells}), die Leerlaufspannung. Dabei spielt es keine
Rolle, ob die Zelle in eine Armbanduhr passt oder einen Lastwagen startet.
```
Reason: the apposition and the "ob" clause trail after the main statement, and "sie" can point to the voltage.

**F86** · Where: ch09_03.tex:36–37 · Severity: suggestion · Pattern: D
Now:
```tex
Die Energie, die eine Zelle liefern kann, verbindet beides, denn die elektrische Arbeit, eine Ladung
durch eine Potentialdifferenz zu bewegen, ist das Produkt aus Ladung und Spannung
```
Proposed:
```tex
Die Energie, die eine Zelle liefern kann, verbindet beides, denn die elektrische Arbeit, die nötig ist, um eine Ladung
durch eine Potentialdifferenz zu bewegen, ist das Produkt aus Ladung und Spannung
```
Reason: "die Arbeit, eine Ladung … zu bewegen" renders "the work to move a charge".

**F87** · Where: ch09_03.tex:40–41 · Severity: suggestion · Pattern: B
Now:
```tex
Amperestunden, multipliziert mit einer Spannung in Volt, ergibt die Energie also unmittelbar in
Wattstunden, wie Aufdrucke sie oft angeben, mit $1\ \mathrm{W\,h}=\SI{\val{s93-Wh}}{\kilo\joule}$.
```
Proposed:
```tex
Amperestunden, multipliziert mit einer Spannung in Volt, ergibt die Energie also unmittelbar in
Wattstunden, wie Aufdrucke sie oft angeben ($1\ \mathrm{W\,h}=\SI{\val{s93-Wh}}{\kilo\joule}$).
```
Reason: the conversion trails as a "mit" tail after the "wie" clause.

**F88** · Where: ch09_03.tex:79–80 · Severity: suggestion · Pattern: D
Now:
```tex
eins hat. Eine Autobatterie wird als sechs Zellen zu je etwa \SI{\val{s93-la-cell}}{\volt} verkauft,
als \val{s93-la-V12}-V-Batterie.
```
Proposed:
```tex
eins hat. Eine Autobatterie aus sechs Zellen zu je etwa \SI{\val{s93-la-cell}}{\volt} wird
als \val{s93-la-V12}-V-Batterie verkauft.
```
Reason: "wird als … verkauft, als …" repeats "als" in English order.

**F89** · Where: ch09_03.tex:82–83 · Severity: suggestion · Pattern: B
Now:
```tex
Aktivitäten der Ionen. Die Säure einer geladenen Batterie, mit mehreren Mol pro Kilogramm, liegt weit
außerhalb des Gültigkeitsbereichs des Debye-Hückel-Gesetzes aus Abschnitt~\ref{sec-ch07-activities};
```
Proposed:
```tex
Aktivitäten der Ionen. Die Säure einer geladenen Batterie enthält mehrere Mol pro Kilogramm und liegt
damit weit außerhalb des Gültigkeitsbereichs des Debye-Hückel-Gesetzes aus Abschnitt~\ref{sec-ch07-activities};
```
Reason: the inserted ", mit mehreren Mol pro Kilogramm," is an English parenthetical.

**F90** · Where: ch09_03.tex:88–90 · Severity: suggestion · Pattern: B
Now:
```tex
Eigenschaften des Lithiums. Sein Redoxpaar hat das negativste Standardpotential in
Tabelle~\ref{tab-ch09-nrn-series}, $E^\circ(\mathrm{Li^+/Li})=\SI{\val{s93-E-li}}{\volt}$, was eine
hohe Spannung verspricht.
```
Proposed:
```tex
Eigenschaften des Lithiums. Sein Redoxpaar hat mit $E^\circ(\mathrm{Li^+/Li})=\SI{\val{s93-E-li}}{\volt}$
das negativste Standardpotential in Tabelle~\ref{tab-ch09-nrn-series}; das verspricht eine
hohe Spannung.
```
Reason: the value follows "Tabelle 9.1" instead of the potential it names, then a "was" tail.

**F91** · Where: ch09_03.tex:103–105 · Severity: suggestion · Pattern: B
Now:
```tex
einer solchen Spannung nicht als Lösungsmittel dienen. Oberhalb von \SI{\val{s93-fc-E}}{\volt}, der
Standardzellspannung der Wasserstoff-Sauerstoff-Zelle, die wir unten für Brennstoffzellen berechnen,
hat eine Zelle genug freie Enthalpie, um Wasser in Wasserstoff und Sauerstoff zu spalten.
```
Proposed:
```tex
einer solchen Spannung nicht als Lösungsmittel dienen. Oberhalb von \SI{\val{s93-fc-E}}{\volt} hat eine
Zelle genug freie Enthalpie, um Wasser in Wasserstoff und Sauerstoff zu spalten. Diese Spannung ist die
Standardzellspannung der Wasserstoff-Sauerstoff-Zelle, die wir unten für Brennstoffzellen berechnen.
```
Reason: a 20-word apposition with relative clause fills the front field before the verb.

**F92** · Where: ch09_03.tex:106–108 · Severity: should-fix · Pattern: B
Now:
```tex
Bleiakkumulator kommt mit etwa \SI{\val{s93-la-cell}}{\volt} nur deshalb aus, weil sich Wasser an
seinen Platten aus Blei und Bleioxid langsam zersetzt, eine Frage der Geschwindigkeit, die die
Thermodynamik nicht entscheidet; einen solchen Spielraum hat eine Lithium-Ionen-Zelle nicht.
```
Proposed:
```tex
Bleiakkumulator kommt mit etwa \SI{\val{s93-la-cell}}{\volt} nur deshalb aus, weil sich Wasser an
seinen Platten aus Blei und Bleioxid langsam zersetzt. Das ist eine Frage der Geschwindigkeit, über
die die Thermodynamik nicht entscheidet; einen solchen Spielraum hat eine Lithium-Ionen-Zelle nicht.
```
Reason: trailing apposition ", eine Frage …, die die Thermodynamik" in which "die" can be read as subject.

**F93** · Where: ch09_03.tex:116–117 · Severity: should-fix · Pattern: E
Now:
```tex
Nennkapazität von \SI{\val{s93-cr-C}}{\milli\ampere\hour}, was bei ihrer Nennspannung
\SI{\val{s93-cr-Wh}}{\watt\hour} oder \SI{\val{s93-cr-E}}{\kilo\joule} ergibt.
```
Proposed:
```tex
Nennkapazität von \SI{\val{s93-cr-C}}{\milli\ampere\hour}; bei ihrer Nennspannung ergibt das
\SI{\val{s93-cr-Wh}}{\watt\hour} oder \SI{\val{s93-cr-E}}{\kilo\joule}.
```
Reason: "bei ihrer Nennspannung 0,x Wh" sets the energy directly after "Nennspannung", as if it were its value (§3a, §3c).

**F94** · Where: ch09_03.tex:119–120 · Severity: should-fix · Pattern: E
Now:
```tex
\SI{\val{s93-aa-C}}{\ampere\hour}, was bei ihrer Nennspannung \SI{\val{s93-aa-Wh}}{\watt\hour} oder
\SI{\val{s93-aa-E}}{\kilo\joule} ergibt.
```
Proposed:
```tex
\SI{\val{s93-aa-C}}{\ampere\hour}; bei ihrer Nennspannung ergibt das \SI{\val{s93-aa-Wh}}{\watt\hour} oder
\SI{\val{s93-aa-E}}{\kilo\joule}.
```
Reason: as F93.

**F95** · Where: ch09_03.tex:186–188 · Severity: should-fix · Pattern: B
Now:
```tex
Nennleistung bei \SI{\val{s93-q-V}}{\volt} und \SI{\val{s93-q-t}}{\celsius}
(\SI{\val{s93-q-TK}}{\kelvin}) abzugeben, bei nur \val{s93-q-frac}\,\% ihrer Standardzellspannung,
und der Verlust hat eine einfache Bedeutung.
```
Proposed:
```tex
Nennleistung bei \SI{\val{s93-q-V}}{\volt} und \SI{\val{s93-q-t}}{\celsius}
(\SI{\val{s93-q-TK}}{\kelvin}) abzugeben, also bei nur \val{s93-q-frac}\,\% ihrer Standardzellspannung.
Der Verlust hat eine einfache Bedeutung.
```
Reason: a second "bei" tail after the infinitive, then an unrelated ", und der Verlust" clause.

**F96** · Where: ch09_03.tex:215 · Severity: suggestion · Pattern: E
Now:
```tex
Kathode auf demselben Metall liegen, kurzgeschlossen über das Metall selbst.
```
Proposed:
```tex
Kathode auf demselben Metall liegen und über das Metall selbst kurzgeschlossen sind.
```
Reason: trailing participle after the relative clause.

**F97** · Where: ch09_03.tex:229 · Severity: suggestion · Pattern: B
Now:
```tex
mit $z=4$ und, für Wasser der Aktivität eins, $Q=1/[(p_\mathrm{O_2}/p^\circ)\,a_\mathrm{H^+}^4]$.
```
Proposed:
```tex
mit $z=4$; für Wasser der Aktivität eins ist $Q=1/[(p_\mathrm{O_2}/p^\circ)\,a_\mathrm{H^+}^4]$.
```
Reason: "und, für …, $Q$" nests a condition inside a verbless list.

**F98** · Where: ch09_03.tex:252 · Severity: suggestion · Pattern: E
Now:
```tex
Sauerstoff-Redoxpaar noch höher, um die Nernst-Steigung pro pH-Einheit, sodass die treibende Spannung der
```
Proposed:
```tex
Sauerstoff-Redoxpaar um die Nernst-Steigung pro pH-Einheit noch höher, sodass die treibende Spannung der
```
Reason: the measure trails after "höher" as an afterthought.

**F99** · Where: ch09_03.tex:271–272 · Severity: suggestion · Pattern: A
Now:
```tex
doch seine Oxidschicht hält Wasser und Sauerstoff vom Metall fern, und das Chrom in nichtrostendem
Stahl bildet eine ähnliche Schicht.
```
Proposed:
```tex
doch seine Oxidschicht hält Wasser und Sauerstoff vom Metall fern. Das Chrom in nichtrostendem
Stahl bildet eine ähnliche Schicht.
```
Reason: ", doch …, und das Chrom" chains a second metal onto the aluminum sentence.

**F100** · Where: ch09_03.tex:287–288 · Severity: suggestion · Pattern: C
Now:
```tex
  (a) \val{s93-igc-t1} min, ist der Angriff eine Kette einzelner kleiner Löcher, jedes viel kürzer
  als der Maßstabsbalken, die einer gekrümmten Korngrenze wie Perlen an einer Schnur folgen.
```
Proposed:
```tex
  (a) \val{s93-igc-t1} min, ist der Angriff eine Kette einzelner kleiner Löcher, die wie Perlen an
  einer Schnur einer gekrümmten Korngrenze folgen; jedes ist viel kürzer als der Maßstabsbalken.
```
Reason: in the long description an apposition separates "Löcher" from their relative clause.

**F101** · Where: ch09_03.tex:310–311 · Severity: should-fix · Pattern: C
Now:
```tex
denn Zinn liegt mit $E^\circ(\mathrm{Sn^{2+}/Sn})=\SI{\val{s93-E-sn}}{\volt}$ in der
Datensammlung, auf der Tabelle~\ref{tab-ch09-nrn-series} beruht, über Eisen, sodass das Eisen zur Anode wird.
```
Proposed:
```tex
denn Zinn liegt mit $E^\circ(\mathrm{Sn^{2+}/Sn})=\SI{\val{s93-E-sn}}{\volt}$ über Eisen (in der
Datensammlung, auf der Tabelle~\ref{tab-ch09-nrn-series} beruht), sodass das Eisen zur Anode wird.
```
Reason: a relative clause splits "liegt … über Eisen"; "liegt … in der Datensammlung" first reads as the statement.

**F102** · Where: ch09_03.tex:325–326 · Severity: should-fix · Pattern: C
Now:
```tex
an Aluminium \SI{\val{s93-pr-al}}{\kilo\gram}; dessen drei Elektronen pro Atom es zur leichtesten Anode für eine
gegebene Ladung machen.
```
Proposed:
```tex
an Aluminium \SI{\val{s93-pr-al}}{\kilo\gram}. Aluminium ist mit seinen drei Elektronen pro Atom die leichteste Anode für eine
gegebene Ladung.
```
Reason: after the semicolon a main clause begins with the relative "dessen" and has verb-final order; it is not a sentence.

**F103** · Where: ch09_03.tex:336–338 · Severity: suggestion · Pattern: B
Now:
```tex
Seine Zellreaktion bringt Silberionen von der rechten Seite auf die linke,
$\mathrm{Ag^+}(a_\mathrm{rechts})\rightarrow\mathrm{Ag^+}(a_\mathrm{links})$, mit $z=1$ und dem
Reaktionsquotienten $Q=a_\mathrm{links}/a_\mathrm{rechts}$.
```
Proposed:
```tex
Seine Zellreaktion
$\mathrm{Ag^+}(a_\mathrm{rechts})\rightarrow\mathrm{Ag^+}(a_\mathrm{links})$ bringt Silberionen von der rechten Seite auf die linke; die Reaktion hat $z=1$ und den
Reaktionsquotienten $Q=a_\mathrm{links}/a_\mathrm{rechts}$.
```
Reason: equation and "mit …" trail after the verb; the equation names "Zellreaktion" (§3c).

**F104** · Where: ch09_03.tex:352–354 · Severity: suggestion · Pattern: E
Now:
```tex
\SI{\val{s93-T}}{\kelvin} entspricht ein zehnfaches Verhältnis einer Spannung von
\SI{\val{s93-cc-1}}{\milli\volt} für $z=1$ und von \SI{\val{s93-cc-2}}{\milli\volt} für $z=2$, der
Nernst-Steigung aus Abschnitt~\ref{sec-ch09-nernst}.
```
Proposed:
```tex
\SI{\val{s93-T}}{\kelvin} entspricht ein zehnfaches Verhältnis der Nernst-Steigung aus
Abschnitt~\ref{sec-ch09-nernst}: einer Spannung von \SI{\val{s93-cc-1}}{\milli\volt} für $z=1$ und
von \SI{\val{s93-cc-2}}{\milli\volt} für $z=2$.
```
Reason: the dative apposition after "für $z=2$" can be read as belonging to $z=2$ only; known before new.

**F105** · Where: ch09_03.tex:359–360 · Severity: should-fix · Pattern: C
Now:
```tex
durch, so würden einige von ihnen, dem Konzentrationsunterschied folgend, nach außen austreten. Die
negativen Ionen, die sie zurücklassen, könnten nicht folgen, und das Innere würde negativ.
```
Proposed:
```tex
durch, so würden einige von ihnen, dem Konzentrationsunterschied folgend, nach außen austreten. Die
zurückbleibenden negativen Ionen könnten nicht folgen, und das Innere würde negativ.
```
Reason: in "die sie zurücklassen" both pronouns are plural, so either can be the subject.

**F106** · Where: ch09_03.tex:430–433 · Severity: suggestion · Pattern: G
Now:
```tex
Gesucht sind die Gleichgewichtspotentiale
$E_\mathrm{K^+}$ und $E_\mathrm{Na^+}$ bei \SI{\val{s93-TB}}{\kelvin} und ihr Vergleich mit einem
typischen Ruhepotential von \SI{\val{s93-rest}}{\milli\volt} und einem typischen Maximum des
Aktionspotentials von $+\SI{\val{s93-peak}}{\milli\volt}$.
```
Proposed:
```tex
Die Gleichgewichtspotentiale
$E_\mathrm{K^+}$ und $E_\mathrm{Na^+}$ bei \SI{\val{s93-TB}}{\kelvin} sind zu berechnen und mit einem
typischen Ruhepotential von \SI{\val{s93-rest}}{\milli\volt} und einem typischen Maximum des
Aktionspotentials von $+\SI{\val{s93-peak}}{\milli\volt}$ zu vergleichen.
```
Reason: as F22: "Gesucht sind … und ihr Vergleich" joins quantities and a nominalized action.

### ch09_03_practice.tex

**F107** · Where: ch09_03_practice.tex:24–28 · Severity: should-fix · Pattern: B
Now:
```tex
Bestimmen Sie mit der Nernst-Gleichung für das Sauerstoff-Redoxpaar bei \SI{\val{s93-T}}{\kelvin}, mit
$E^\circ(\mathrm{O_2/H_2O})=\SI{\val{s93-co-Eo2}}{\volt}$ und $p_\mathrm{O_2}/p^\circ=\val{s93-co-xo2}$,
das Potential $E(\mathrm{O_2/H_2O})$ in diesem Regen und die treibende Spannung der Korrosion von
Eisen, mit $E(\mathrm{Fe^{2+}/Fe})=\SI{\val{s93-co-Fe}}{\volt}$ wie in
Abschnitt~\ref{sec-ch09-applications}.
```
Proposed:
```tex
Gegeben sind $E^\circ(\mathrm{O_2/H_2O})=\SI{\val{s93-co-Eo2}}{\volt}$ und $p_\mathrm{O_2}/p^\circ=\val{s93-co-xo2}$
sowie, wie in Abschnitt~\ref{sec-ch09-applications}, $E(\mathrm{Fe^{2+}/Fe})=\SI{\val{s93-co-Fe}}{\volt}$.
Bestimmen Sie mit der Nernst-Gleichung für das Sauerstoff-Redoxpaar bei \SI{\val{s93-T}}{\kelvin}
das Potential $E(\mathrm{O_2/H_2O})$ in diesem Regen und die treibende Spannung der Korrosion von
Eisen.
```
Reason: two "mit"-insertions with three formulas surround the objects of "Bestimmen Sie"; the data first make the task readable.

**F108** · Where: ch09_03_practice.tex:48–49 · Severity: suggestion · Pattern: C
Now:
```tex
ändert sich dann $E_\mathrm{K^+}$ bei \SI{\val{s93-TB}}{\kelvin}? Warum verschiebt das das
Ruhepotential von Herz- und Nervenzellen in Richtung der Erregungsschwelle?}
```
Proposed:
```tex
ändert sich dann $E_\mathrm{K^+}$ bei \SI{\val{s93-TB}}{\kelvin}? Warum verschiebt sich dadurch das
Ruhepotential von Herz- und Nervenzellen in Richtung der Erregungsschwelle?}
```
Reason: "verschiebt das das Ruhepotential" makes the reader sort out two "das".

**F109** · Where: ch09_03_practice.tex:51–52 · Severity: suggestion · Pattern: B
Now:
```tex
zwei Salzlösungen und wirkt als Kondensator, mit einer spezifischen Membrankapazität von
\SI{\val{s93-p1-Cm}}{\micro\farad\per\centi\metre\squared} für Neuronen.
```
Proposed:
```tex
zwei Salzlösungen und wirkt als Kondensator; bei Neuronen beträgt ihre spezifische Membrankapazität
\SI{\val{s93-p1-Cm}}{\micro\farad\per\centi\metre\squared}.
```
Reason: "mit …" and "für Neuronen" trail after the verb.

**F110** · Where: ch09_03_practice.tex:55–57 · Severity: suggestion · Pattern: E
Now:
```tex
(b) Vergleichen Sie für eine kugelförmige Zelle mit dem Radius \SI{\val{s93-p1-r}}{\micro\metre}, die
innen Kaliumionen mit \SI{\val{s93-c-k-in}}{\milli\mole\per\litre} enthält, die Zahl der
durchtretenden Ionen mit der Zahl der Kaliumionen in der Zelle.
```
Proposed:
```tex
(b) Eine kugelförmige Zelle mit dem Radius \SI{\val{s93-p1-r}}{\micro\metre} enthält innen
Kaliumionen mit \SI{\val{s93-c-k-in}}{\milli\mole\per\litre}. Vergleichen Sie die Zahl der
durchtretenden Ionen mit der Zahl der Kaliumionen in der Zelle.
```
Reason: 20 words of data with a relative clause sit between "Vergleichen Sie" and its object.

**F111** · Where: ch09_03_practice.tex:60–62 · Severity: suggestion · Pattern: B
Now:
```tex
einer Nervenzelle hinaus und zwei Kaliumionen hinein, bei \SI{\val{s93-TB}}{\kelvin} und
$E_\mathrm{mem}=\SI{\val{s93-rest}}{\milli\volt}$, mit den Konzentrationen aus
Beispiel~\ref{ex-ch09-app-nerve}. (a)
```
Proposed:
```tex
einer Nervenzelle hinaus und zwei Kaliumionen hinein. Die Temperatur beträgt \SI{\val{s93-TB}}{\kelvin},
das Membranpotential $E_\mathrm{mem}=\SI{\val{s93-rest}}{\milli\volt}$; die Konzentrationen sind die aus
Beispiel~\ref{ex-ch09-app-nerve}. (a)
```
Reason: the conditions trail after "hinein" as two prepositional tails.

**F112** · Where: ch09_03_practice.tex:62–65 · Severity: should-fix · Pattern: B
Now:
```tex
Berechnen Sie die freie Enthalpie, die nötig ist, um ein Mol
Natriumionen hinauszubefördern, gegen ihr Konzentrationsverhältnis und gegen das Membranpotential,
und um ein Mol Kaliumionen hineinzubefördern, gegen ihr Konzentrationsverhältnis, aber unterstützt
vom Membranpotential.
```
Proposed:
```tex
Berechnen Sie die freie Enthalpie, die nötig ist, um ein Mol
Natriumionen gegen ihr Konzentrationsverhältnis und gegen das Membranpotential hinauszubefördern,
und um ein Mol Kaliumionen gegen ihr Konzentrationsverhältnis, aber vom Membranpotential unterstützt,
hineinzubefördern.
```
Reason: the "gegen" phrases trail after the infinitives, so the reader must reattach them.

**F113** · Where: ch09_03_practice.tex:77–78 · Severity: suggestion · Pattern: B
Now:
```tex
Wert von $[\mathrm{ADP}][\mathrm{P_i}]/[\mathrm{ATP}]$, mit jeder Konzentration in
$\mathrm{mol\,L^{-1}}$, bei dem die Hydrolyse eines ATP einen Zyklus antreiben kann.}
```
Proposed:
```tex
Wert von $[\mathrm{ADP}][\mathrm{P_i}]/[\mathrm{ATP}]$ (jede Konzentration in
$\mathrm{mol\,L^{-1}}$), bei dem die Hydrolyse eines ATP einen Zyklus antreiben kann.}
```
Reason: the inserted "mit …" separates "Wert" from its relative clause "bei dem".

**F114** · Where: ch09_03_practice.tex:79–85 · Severity: should-fix · Pattern: E
Now:
```tex
\challengeitem{chl-ch09-app-specific}{(a) Berechnen Sie aus
$\Delta_\mathrm{r}G^\circ=-\SI{\val{s93-la-G}}{\kilo\joule\per\mole}$ der mit Hydrogensulfationen
formulierten Zellreaktion des Bleiakkumulators, mit jeder Spezies bei der Aktivität eins, und den
molaren Massen von Pb (\SI{\val{s93-p3-MPb}}{\gram\per\mole}),
$\mathrm{PbO_2}$ (\SI{\val{s93-p3-MPbO2}}{\gram\per\mole}) und $\mathrm{H_2SO_4}$
(\SI{\val{s93-p3-MH2SO4}}{\gram\per\mole}) die größte elektrische Energie, die die Reaktion pro
Kilogramm Reaktanten liefern kann;
```
Proposed:
```tex
\challengeitem{chl-ch09-app-specific}{(a) Wie viel elektrische Energie kann die Zellreaktion des
Bleiakkumulators höchstens pro Kilogramm Reaktanten liefern? Verwenden Sie
$\Delta_\mathrm{r}G^\circ=-\SI{\val{s93-la-G}}{\kilo\joule\per\mole}$ der mit Hydrogensulfationen
formulierten Reaktion, mit jeder Spezies bei der Aktivität eins, und die
molaren Massen von Pb (\SI{\val{s93-p3-MPb}}{\gram\per\mole}),
$\mathrm{PbO_2}$ (\SI{\val{s93-p3-MPbO2}}{\gram\per\mole}) und $\mathrm{H_2SO_4}$
(\SI{\val{s93-p3-MH2SO4}}{\gram\per\mole});
```
Reason: about 40 words of data stand between "Berechnen Sie aus" and its object, which then carries "die die Reaktion".

### ch09_03_solutions.tex

**F115** · Where: ch09_03_solutions.tex:39–40 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{\val{s93-e3-drive}}{\volt}$,
auf zwei Nachkommastellen angegeben, weil das Eisenpotential zwei hat.
```
Proposed:
```tex
${}=\SI{\val{s93-e3-drive}}{\volt}$;
sie ist auf zwei Nachkommastellen angegeben, weil das Eisenpotential zwei hat.
```
Reason: the participle tail after the result has no subject.

**F116** · Where: ch09_03_solutions.tex:61 · Severity: should-fix · Pattern: C
Now:
```tex
negativ. Weil das Ruhepotential $E_\mathrm{K^+}$ eng folgt, verschiebt es sich in Richtung der
```
Proposed:
```tex
negativ. Weil das Ruhepotential dem Gleichgewichtspotential $E_\mathrm{K^+}$ eng folgt, verschiebt es sich in Richtung der
```
Reason: without an article either noun can be the subject of "folgt"; the dative article settles who follows whom.

**F117** · Where: ch09_03_solutions.tex:65–66 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\val{s93-p1-q-m}\times10^{\val{s93-p1-q-e}}\ \mathrm{C\,cm^{-2}}$, wie die Kapazität auf eine
signifikante Stelle angegeben.
```
Proposed:
```tex
${}=\val{s93-p1-q-m}\times10^{\val{s93-p1-q-e}}\ \mathrm{C\,cm^{-2}}$; wie die Kapazität ist das
Ergebnis auf eine signifikante Stelle angegeben.
```
Reason: the participle tail "wie die Kapazität … angegeben" first reads as a statement about the capacitance.

**F118** · Where: ch09_03_solutions.tex:128–129 · Severity: should-fix · Pattern: C
Now:
```tex
$\val{s93-p2-Q1-m}\times10^{\val{s93-p2-Q1-e}}$ auf die eine Stelle, die eine Exponentialfunktion
einer unsicheren freien Enthalpie hergibt.
```
Proposed:
```tex
$\val{s93-p2-Q1-m}\times10^{\val{s93-p2-Q1-e}}$ auf eine Stelle genau; mehr gibt eine Exponentialfunktion
einer unsicheren freien Enthalpie nicht her.
```
Reason: "die eine Stelle, die eine Exponentialfunktion" can be read with "die" as subject, and "die eine" first reads as "the one".

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 4 | 8 | 12 |
| B trailing appositions, formulas or values misplaced (§3c) | 13 | 43 | 56 |
| C nested relatives, participle chains, two-way pronouns | 9 | 9 | 18 |
| D calques | 2 | 7 | 9 |
| E English information order | 4 | 12 | 16 |
| F same stem twice | 0 | 3 | 3 |
| G nominal style | 1 | 3 | 4 |
| **Total** | **33** | **85** | **118** |

By file: opener 0; 9.1 section 30, practice 4, solutions 3; 9.2 section 30, practice 7, solutions 7; 9.3 section 25,
practice 8, solutions 4.

Paragraphs: 199 units (prose blocks of the three sections and the opener, each figure description, caption, table
note, box step and boxed paragraph, and each practice item and solution counted once; counted by script). 31 contain
at least one should-fix: **15.6 %**. With suggestions, 93 units (46.7 %) carry a flag.

Not flagged on purpose: "Division beider Seiten durch … ergibt" and similar operation nouns in derivations (normal
German mathematical prose), short "die die" relatives whose verb number settles the reading, the fixed phrase "die
Reaktion, wie sie formuliert ist" (term base G), comma-separated reaction equations that close a sentence with
nothing after them, the "man" in "beurteilt man" and "Addiert man", the book's "wir"/"Sie" register, locked terms,
and the many sentences that are merely phrased differently from how I would phrase them.

## Verdict

Chapter 9 is correct, terminologically clean German. To a German professor of physical chemistry it reads in
places like a careful translation, in about one paragraph in six (15.6 %, slightly fewer than Chapter 10's 17.6 %).
The dominant fault is again English placement: appositions, cell diagrams, equations and values after the verb or
after the wrong noun (§3c, P4), nearly half the flags. Next come relative pronouns that can be read two ways and
long data insertions in practice statements. One sentence is ungrammatical (F102, a main clause beginning with
"dessen"), and one value stands where it reads as the value of the wrong noun (F93, F94, "Nennspannung 0,x Wh").
The derivations, the worked examples' calculations and most solutions read naturally; the stiffness clusters in
the number-carrying prose of the aluminum box (9.1), the standard-potential subsection (9.2), the battery and fuel
cell passages (9.3) and the longer challenge statements.

## For OS

Every proposed rewrite was checked against `book/src/ch09_*.tex`; each keeps all statements, conditions, signs and
numbers. Four points for OS:

1. F84: the English says "its potential is the signal that the nerve carries"; "its" may be the cell's or the
   "reaction's". The proposal reads "das Potential der Zelle"; "das Membranpotential" would anticipate a term that
   9.3 defines later.
2. F104: the English apposition "the Nernst slope of Section 9.2" follows both values (for $z=1$ and for
   $z=2$), although 9.2 defines the Nernst slope as $RT\ln10/F$. The proposal keeps that reading; an English 2.1 fix
   ("the Nernst slope divided by $z$") would be a content change, not a fluency one.
3. Connectives added where the English carries the link by word order or comma: "so" (F4), "eigenen" (F24), "dabei"
   (F28), "also" (F16, F95), "und zwar" (F65), "damit" (F89), "erwartungsgemäß" for "as they should" (F81).
4. Outside this role: `ch09_02_solutions.tex` lines 29 and 58 contain hand-typed precision figures ("0{,}01 kJ mol⁻¹",
   "0,1 mV", "1 mV"), taken over from `book/src/ch09_02_solutions.tex` lines 28–29 and 56. Not flagged here; a
   question for rule 1 in English 2.1.
