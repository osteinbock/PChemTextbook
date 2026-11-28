# Fluency flags, Chapter 23 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, version 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`)
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md`, CLAUDE.md rules 1–3, `translations/de/checks/ch10/fluency_sample_os.md`
  (pronoun rule); `translations/de/checks/ch10/fluency_flags.md` as the format model
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch23_opener.tex`,
  `ch23_01.tex` … `ch23_03.tex`, `ch23_01_practice.tex` … `ch23_03_practice.tex`, `ch23_01_solutions.tex` …
  `ch23_03_solutions.tex`, as found on 2026-11-24; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script, file read in text mode). Every macro,
  `\val`, `\SI`, `\ref`, `\term` and number is kept; no number is typed.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle insertions and ambiguous pronouns (a relative or personal
  pronoun that can point to two nouns or be read as subject or object); (D) calques; (E) English information order;
  (F) the same stem twice; (G) nominal style.
- No rewrite leaves a relative pronoun that can point to two nouns or be read as subject or object
  (`checks/ch10/fluency_sample_os.md`); where a rewrite needs a pronoun, the noun is repeated instead.

## Flags

### ch23_opener.tex

**F1** · Where: ch23_opener.tex:8–9 · Severity: should-fix · Pattern: A
Now:
```tex
später, und ein Rubinstab lieferte im Jahr \val{s233-ruby-year} das erste Laserlicht, mit einer
Wellenlänge von \SI{\val{s233-ruby-nm}}{\nano\metre}.
```
Proposed:
```tex
später. Ein Rubinstab lieferte im Jahr \val{s233-ruby-year} das erste Laserlicht; es hatte eine
Wellenlänge von \SI{\val{s233-ruby-nm}}{\nano\metre}.
```
Reason: the GFP sentence runs on with ", und ein Rubinstab", and the wavelength trails as a "mit" tail.

**F2** · Where: ch23_opener.tex:10 · Severity: suggestion · Pattern: A
Now:
```tex
ein höheres Orbital übergeht, und sie unterscheiden sich darin
```
Proposed:
```tex
ein höheres Orbital übergeht; sie unterscheiden sich darin
```
Reason: the contrast between the common start and the different endings reads better as two clauses.

### ch23_01.tex

**F3** · Where: ch23_01.tex:7–9 · Severity: should-fix · Pattern: A
Now:
```tex
$\beta$-Carotin ist orange und Benzol farblos, und Abschnitt~\ref{sec-ch20-huckel} hat den
Unterschied auf den Abstand zwischen dem höchsten besetzten und dem niedrigsten unbesetzten
$\pi$-Orbital zurückgeführt, der mit wachsender Länge einer konjugierten Kette schrumpft.
```
Proposed:
```tex
$\beta$-Carotin ist orange, Benzol farblos. Abschnitt~\ref{sec-ch20-huckel} hat den
Unterschied auf den Abstand zwischen dem höchsten besetzten und dem niedrigsten unbesetzten
$\pi$-Orbital zurückgeführt; dieser Abstand schrumpft mit wachsender Länge einer konjugierten Kette.
```
Reason: ", und Abschnitt" opens a new subject, and the relative "der" stands fourteen words after "Abstand".

**F4** · Where: ch23_01.tex:27–29 · Severity: should-fix · Pattern: C
Now:
```tex
Die Bezeichnungen der
beiden Zustände legen fest, ob Licht sie verbinden kann, und die Art des Orbitals, das das Elektron
verlässt, und des Orbitals, in das es eintritt, legt Wellenlänge und Stärke der Bande fest.
```
Proposed:
```tex
Die Bezeichnungen der
beiden Zustände legen fest, ob Licht sie verbinden kann. Wellenlänge und Stärke der Bande hängen
von der Art der beiden Orbitale ab, zwischen denen das Elektron wechselt.
```
Reason: "die Art des Orbitals, das das …, und des Orbitals, in das …, legt" nests two relatives before the verb.

**F5** · Where: ch23_01.tex:36–37 · Severity: suggestion · Pattern: D
Now:
```tex
jetzt als molarer
  Extinktionskoeffizient $\varepsilon$ gegen die Wellenlänge, normiert
```
Proposed:
```tex
jetzt als molarer
  Extinktionskoeffizient $\varepsilon$ gegen die Wellenlänge aufgetragen, normiert
```
Reason: "gegen die Wellenlänge" without "aufgetragen" renders the English "against wavelength".

**F6** · Where: ch23_01.tex:46–47 · Severity: should-fix · Pattern: C
Now:
```tex
Die Zustände eines Atoms tragen die Termsymbole von Gl.~\ref{eq-ch18-ter-symbol}, die auf dem
Gesamtbahndrehimpuls der Elektronen aufbauen.
```
Proposed:
```tex
Die Zustände eines Atoms tragen die Termsymbole von Gl.~\ref{eq-ch18-ter-symbol}; diese Symbole
bauen auf dem Gesamtbahndrehimpuls der Elektronen auf.
```
Reason: the plural "die" can point to "Zustände" or "Termsymbole"; the English means the symbols.

**F7** · Where: ch23_01.tex:50–52 · Severity: should-fix · Pattern: A
Now:
```tex
Ein $\sigma$-Elektron trägt zu dieser Komponente nichts bei und ein $\pi$-Elektron eine
Einheit in der einen oder der anderen Richtung, und die Beiträge aller Elektronen addieren sich mit
ihren Vorzeichen.
```
Proposed:
```tex
Ein $\sigma$-Elektron trägt zu dieser Komponente nichts bei, ein $\pi$-Elektron eine
Einheit in der einen oder der anderen Richtung. Die Beiträge aller Elektronen addieren sich mit
ihren Vorzeichen.
```
Reason: after the gapped "und ein π-Elektron eine Einheit" a second ", und" makes the reader re-parse.

**F8** · Where: ch23_01.tex:58 · Severity: suggestion · Pattern: B
Now:
```tex
Die Multiplizität $2S+1$ steht wie bei Atomen links oben, mit der Gesamtspinquantenzahl $S$.
```
Proposed:
```tex
Die Multiplizität $2S+1$ ($S$ ist die Gesamtspinquantenzahl) steht wie bei Atomen links oben.
```
Reason: the definition of S trails after the verb as a "mit" tail.

**F9** · Where: ch23_01.tex:62–65 · Severity: should-fix · Pattern: C
Now:
```tex
Ein
$\Sigma$-Zustand trägt rechts oben ein weiteres Vorzeichen, $+$ oder $-$, das festhält, ob seine
Wellenfunktion bei Spiegelung an einer Ebene, die die Achse enthält, ihr Vorzeichen behält oder
wechselt.
```
Proposed:
```tex
Ein
$\Sigma$-Zustand trägt rechts oben ein weiteres Vorzeichen ($+$ oder $-$). Es hält fest, ob die
Wellenfunktion des Zustands ihr Vorzeichen behält oder wechselt, wenn man sie an einer Ebene durch die
Achse spiegelt.
```
Reason: apposition, relative clause and a nested "die die" relative before "behält oder wechselt".

**F10** · Where: ch23_01.tex:69–71 · Severity: suggestion · Pattern: A
Now:
```tex
Auch die Spins paaren sich, also ist $\Lambda=0$ und $S=0$, wie bei den gefüllten
Unterschalen eines Atoms, und eine aus gefüllten Schalen aufgebaute Wellenfunktion behält bei der
Spiegelung ihr Vorzeichen.
```
Proposed:
```tex
Auch die Spins paaren sich; also ist $\Lambda=0$ und $S=0$, wie bei den gefüllten
Unterschalen eines Atoms. Eine aus gefüllten Schalen aufgebaute Wellenfunktion behält außerdem bei der
Spiegelung ihr Vorzeichen.
```
Reason: three statements in one comma chain; the reflection result is a separate fact.

**F11** · Where: ch23_01.tex:96 · Severity: suggestion · Pattern: A
Now:
```tex
ist, und Abschnitt~\ref{sec-ch21-selection} hat gezeigt, wie die Symmetrie allein dieses Integral
```
Proposed:
```tex
ist. Abschnitt~\ref{sec-ch21-selection} hat gezeigt, wie die Symmetrie allein dieses Integral
```
Reason: ", und Abschnitt … hat gezeigt" joins a condition and a back reference with a new subject.

**F12** · Where: ch23_01.tex:101–102 · Severity: should-fix · Pattern: D
Now:
```tex
Die zweite, $\Delta S=0$, ist die Spinregel
der Atome, mit demselben Grund:
```
Proposed:
```tex
Die zweite, $\Delta S=0$, ist die Spinregel
der Atome und gilt aus demselben Grund:
```
Reason: "mit demselben Grund" is a calque; German says "aus demselben Grund".

**F13** · Where: ch23_01.tex:104 · Severity: suggestion · Pattern: D
Now:
```tex
angewandt auf ein ganzes Molekül, sodass sich ein g-Zustand nur mit einem u-Zustand verbindet.
```
Proposed:
```tex
angewandt auf ein ganzes Molekül: Ein g-Zustand verbindet sich nur mit einem u-Zustand.
```
Reason: "sodass" renders "so that", but the clause states the rule, not a consequence.

**F14** · Where: ch23_01.tex:132–133 · Severity: should-fix · Pattern: B
Now:
```tex
Diese Mischung von Elektronen- und Schwingungsbewegung ist die
\term{vibronische Kopplung}, der Effekt hinter schwachen symmetrieverbotenen Banden.
```
Proposed:
```tex
Diese Mischung von Elektronen- und Schwingungsbewegung ist die
\term{vibronische Kopplung}; auf sie gehen schwache symmetrieverbotene Banden zurück.
```
Reason: trailing apposition with the calque "der Effekt hinter" ("the effect behind").

**F15** · Where: ch23_01.tex:142–143 · Severity: suggestion · Pattern: A
Now:
```tex
etwa \val{s231-t-ratio}-mal so lange, also
stehen die Kerne nahezu still, während sich das Elektron bewegt.
```
Proposed:
```tex
etwa \val{s231-t-ratio}-mal so lange. Die Kerne
stehen also nahezu still, während sich das Elektron bewegt.
```
Reason: the conclusion gets its own sentence after the comparison.

**F16** · Where: ch23_01.tex:150–152 · Severity: should-fix · Pattern: A
Now:
```tex
So sind $v'$ und $v''$ die Schwingungsquantenzahlen der beiden
Zustände und $R_\mathrm{e}'$ und $R_\mathrm{e}''$ ihre Bindungslängen, und eine Absorption wird in
der Form oben~$\leftarrow$~unten geschrieben, wie in B~$\leftarrow$~X.
```
Proposed:
```tex
So sind $v'$ und $v''$ die Schwingungsquantenzahlen der beiden
Zustände, $R_\mathrm{e}'$ und $R_\mathrm{e}''$ ihre Bindungslängen. Eine Absorption schreiben wir in
der Form oben~$\leftarrow$~unten, wie in B~$\leftarrow$~X.
```
Reason: five "und" in one sentence; the reader loses which "und" joins what.

**F17** · Where: ch23_01.tex:168–170 · Severity: should-fix · Pattern: C
Now:
```tex
Mit unserem Skript aus gemessenen spektroskopischen Konstanten berechnet,
  mit Kurven der Morse-Form, die die Niveaus nahe dem Boden jeder Mulde wiedergeben, nicht aber die
  Tiefe der Mulden.}
```
Proposed:
```tex
Mit unserem Skript aus gemessenen spektroskopischen Konstanten berechnet.
  Die Kurven haben Morse-Form; sie geben die Niveaus nahe dem Boden jeder Mulde wieder, nicht aber die
  Tiefe der Mulden.}
```
Reason: two "mit" phrases and a "die die" relative hang on a participle fragment.

**F18** · Where: ch23_01.tex:199–201 · Severity: should-fix · Pattern: C
Now:
```tex
ergeben die Faktoren von einem unteren Niveau aus, summiert
über alle oberen Niveaus, zusammen eins, einschließlich der Zustände oberhalb der
Dissoziationsgrenze.
```
Proposed:
```tex
ergeben die Faktoren von einem unteren Niveau aus zusammen eins,
wenn wir sie über alle oberen Niveaus summieren, die Zustände oberhalb der
Dissoziationsgrenze eingeschlossen.
```
Reason: the participle insertion "summiert über …" splits verb and object.

**F19** · Where: ch23_01.tex:204–205 · Severity: should-fix · Pattern: B
Now:
```tex
und die ganze Bande zöge sich auf die 0--0-Linie zusammen,
den Übergang von $v''=0$ nach $v'=0$.
```
Proposed:
```tex
und die ganze Bande zöge sich auf die 0--0-Linie
(den Übergang von $v''=0$ nach $v'=0$) zusammen.
```
Reason: the apposition identifying the 0–0 line stands after the verb (§3c).

**F20** · Where: ch23_01.tex:207–208 · Severity: should-fix · Pattern: B
Now:
```tex
Die Bande breitet sich dann zu einer \term{Schwingungsprogression} aus,
einer Folge von Linien
```
Proposed:
```tex
Die Bande verteilt sich dann auf eine \term{Schwingungsprogression},
eine Folge von Linien
```
Reason: the defining apposition is cut off from its noun by the separable prefix "aus" (§3c).

**F21** · Where: ch23_01.tex:215–216 · Severity: suggestion · Pattern: C
Now:
```tex
unter dem Niveau, das die senkrechte Linie
erreicht.
```
Proposed:
```tex
unter dem Niveau, auf das die senkrechte Linie
trifft.
```
Reason: "das die senkrechte Linie erreicht" can be read with "das" as subject or as object.

**F22** · Where: ch23_01.tex:263–265 · Severity: suggestion · Pattern: E
Now:
```tex
Die schwache Bande des Azobenzols ist aus dem gemessenen
  Spektrum abgelesen, nach Mittelung über \SI{\val{s231-azo-avg}}{\nano\metre} auf jeder Seite, und
  für
```
Proposed:
```tex
Die schwache Bande des Azobenzols ist nach Mittelung über
  \SI{\val{s231-azo-avg}}{\nano\metre} auf jeder Seite aus dem gemessenen Spektrum abgelesen;
  für
```
Reason: the "nach Mittelung" phrase trails after the participle in English order.

**F23** · Where: ch23_01.tex:276–278 · Severity: suggestion · Pattern: G
Now:
```tex
Gesucht ist eine Abschätzung des
0--0-Franck-Condon-Faktors jeder Bande und die Entscheidung, welche Bande eine einzelne starke Linie
ist.
```
Proposed:
```tex
Wir schätzen den
0--0-Franck-Condon-Faktor jeder Bande ab und entscheiden, welche Bande eine einzelne starke Linie
ist.
```
Reason: two nouns ("Abschätzung", "Entscheidung") under a singular "ist"; verbs read better.

**F24** · Where: ch23_01.tex:282–283 · Severity: suggestion · Pattern: F
Now:
```tex
Wir nehmen die Frequenz des unteren Zustands, in dem das Molekül startet,
und nehmen an,
```
Proposed:
```tex
Wir verwenden die Frequenz des unteren Zustands, in dem das Molekül startet,
und nehmen an,
```
Reason: "nehmen … und nehmen an" uses the same verb twice in two senses.

**F25** · Where: ch23_01.tex:313–315 · Severity: should-fix · Pattern: C
Now:
```tex
Die Morse-Rechnung hinter
Abbildung~\ref{fig-ch23-ele-fc}, mit den eigenen Konstanten jedes Zustands und für $\mathrm{N_2^+}$
wiederholt, ergibt für $\mathrm{N_2^+}$ den Wert \val{s231-fc-n-num} und für Iod den Wert
```
Proposed:
```tex
Die Morse-Rechnung, auf der
Abbildung~\ref{fig-ch23-ele-fc} beruht, verwendet die eigenen Konstanten jedes Zustands. Für $\mathrm{N_2^+}$
wiederholt, ergibt sie den Wert \val{s231-fc-n-num}; für Iod ergibt sie den Wert
```
Reason: "Rechnung hinter" is a calque, and a participle chain separates subject and verb; the order of the two values (N₂⁺, then iodine) is kept, so "Der zweite Wert" still means iodine.

**F26** · Where: ch23_01.tex:318–319 · Severity: suggestion · Pattern: C
Now:
```tex
Die Verschiebung, bei Iod \val{s231-ex-dre-ratio}-mal so groß und im Exponenten
quadriert, zählt weit mehr als die Massen.
```
Proposed:
```tex
Die Verschiebung ist bei Iod \val{s231-ex-dre-ratio}-mal so groß und geht im Exponenten
quadriert ein; sie zählt weit mehr als die Massen.
```
Reason: the participle insertion between subject and verb carries the argument; it reads better as a clause.

**F27** · Where: ch23_01.tex:329–330 · Severity: suggestion · Pattern: A
Now:
```tex
Stöße mit Lösungsmittelmolekülen verbreitern jede Linie, und die etwas
unterschiedliche Umgebung
```
Proposed:
```tex
Stöße mit Lösungsmittelmolekülen verbreitern jede Linie. Die etwas
unterschiedliche Umgebung
```
Reason: two causes in one chain of about 40 words ending in a "sodass" clause.

**F28** · Where: ch23_01.tex:335–336 · Severity: should-fix · Pattern: B
Now:
```tex
Die Atomgruppe, in der ein Elektronenübergang stattfindet, der \term{Chromophor}, legt fest, wo die
Bande liegt und wie stark sie ist, und der Rest des Moleküls stimmt sie meist nur fein ab.
```
Proposed:
```tex
Die Atomgruppe, in der ein Elektronenübergang stattfindet, heißt \term{Chromophor}. Der Chromophor legt fest, wo die
Bande liegt und wie stark sie ist; der Rest des Moleküls stimmt sie meist nur fein ab.
```
Reason: the defining term arrives as an apposition between relative clause and verb, then ", und" adds a third clause.

**F29** · Where: ch23_01.tex:346–349 · Severity: suggestion · Pattern: B
Now:
```tex
Erlaubte $\pi\rightarrow\pi^{*}$-Banden sind die
stärksten in Tabelle~\ref{tab-ch23-ele-chromo}, mit
$\varepsilon_\mathrm{max}={}$\val{s231-tab-car-eps}~$\mathrm{L\,mol^{-1}\,cm^{-1}}$ für
$\beta$-Carotin.
```
Proposed:
```tex
Erlaubte $\pi\rightarrow\pi^{*}$-Banden sind die
stärksten in Tabelle~\ref{tab-ch23-ele-chromo}; $\beta$-Carotin erreicht
$\varepsilon_\mathrm{max}={}$\val{s231-tab-car-eps}~$\mathrm{L\,mol^{-1}\,cm^{-1}}$.
```
Reason: the value trails as a "mit … für" tail after the predicate.

**F30** · Where: ch23_01.tex:369–371 · Severity: should-fix · Pattern: B
Now:
```tex
mit
$\varepsilon_\mathrm{max}=\val{s231-tab-ni-eps}\ \mathrm{L\,mol^{-1}\,cm^{-1}}$, einem Wert, der um
den Faktor \val{s231-carni-ratio} kleiner ist als der von $\beta$-Carotin.
```
Proposed:
```tex
mit
$\varepsilon_\mathrm{max}=\val{s231-tab-ni-eps}\ \mathrm{L\,mol^{-1}\,cm^{-1}}$; dieser Wert ist um
den Faktor \val{s231-carni-ratio} kleiner als der von $\beta$-Carotin.
```
Reason: ", einem Wert, der …" is the trailing apposition named in the role file.

**F31** · Where: ch23_01.tex:391–392 · Severity: suggestion · Pattern: C
Now:
```tex
jetzt als
$\pi\rightarrow\pi^{*}$-Progression lesen, die das Lösungsmittel verwischt hat.
```
Proposed:
```tex
jetzt als
vom Lösungsmittel verwischte $\pi\rightarrow\pi^{*}$-Progression lesen.
```
Reason: in "die das Lösungsmittel verwischt hat" either noun can be read as the subject.

**F32** · Where: ch23_01.tex:392–395 · Severity: should-fix · Pattern: B
Now:
```tex
Ihre beiden Höcker
liegen etwa $\val{s231-car-dpk}\ \mathrm{cm^{-1}}$ auseinander, eine Schwingungsstufe der angeregten
Kette, und der Höcker bei \SI{\val{s231-car-pk2}}{\nano\metre}, bei der längsten Wellenlänge, ist
vermutlich die 0--0-Linie.
```
Proposed:
```tex
Ihre beiden Höcker
liegen etwa $\val{s231-car-dpk}\ \mathrm{cm^{-1}}$ auseinander; das ist eine Schwingungsstufe der angeregten
Kette. Der Höcker bei \SI{\val{s231-car-pk2}}{\nano\metre} liegt bei der längsten Wellenlänge und ist
vermutlich die 0--0-Linie.
```
Reason: an apposition after the verb, then ", und" with a second apposition inside the subject.

### ch23_01_practice.tex

**F33** · Where: ch23_01_practice.tex:19–20 · Severity: suggestion · Pattern: B
Now:
```tex
haben Banden im Ultraviolett, die von ihren Grundzuständen ausgehen, bei $\mathrm{N_2}$ von
X~${}^{1}\Sigma_\mathrm{g}^{+}$ und bei $\mathrm{O_2}$ von X~${}^{3}\Sigma_\mathrm{g}^{-}$.
```
Proposed:
```tex
haben Banden im Ultraviolett, die von ihren Grundzuständen ausgehen (bei $\mathrm{N_2}$ von
X~${}^{1}\Sigma_\mathrm{g}^{+}$, bei $\mathrm{O_2}$ von X~${}^{3}\Sigma_\mathrm{g}^{-}$).
```
Reason: the two ground states trail after the relative clause as a loose apposition.

**F34** · Where: ch23_01_practice.tex:32–33 · Severity: should-fix · Pattern: D
Now:
```tex
Eine Rechnung mit Kurven der Morse-Form für beide Zustände, wie die
hinter Abbildung~\ref{fig-ch23-ele-fc}, gibt
```
Proposed:
```tex
Eine Rechnung mit Kurven der Morse-Form für beide Zustände, wie sie
Abbildung~\ref{fig-ch23-ele-fc} zugrunde liegt, gibt
```
Reason: "wie die hinter Abbildung" renders "like the one behind Figure".

**F35** · Where: ch23_01_practice.tex:58 · Severity: should-fix · Pattern: C
Now:
```tex
$-1$ Einheiten betragen, jedes mit Spin nach oben oder nach unten.
```
Proposed:
```tex
$-1$ Einheiten betragen; jedes Elektron hat dabei Spin nach oben oder nach unten.
```
Reason: neuter "jedes" can point to "Orbital" or "Elektron"; only electrons carry the spin.

**F36** · Where: ch23_01_practice.tex:73–74 · Severity: should-fix · Pattern: D
Now:
```tex
eine längere Rechnung nach dem Muster von \ref{chl-ch23-ele-gauss} den Faktor von $v''=0$ zu jedem
oberen Niveau als $\mathrm{e}^{-s}s^{v'}/v'!$, wobei
```
Proposed:
```tex
eine längere Rechnung nach dem Muster von \ref{chl-ch23-ele-gauss} für den Faktor von $v''=0$ zu jedem
oberen Niveau den Ausdruck $\mathrm{e}^{-s}s^{v'}/v'!$, wobei
```
Reason: "ergibt den Faktor … als" is a calque of "gives the factor … as".

**F37** · Where: ch23_01_practice.tex:77–78 · Severity: suggestion · Pattern: F
Now:
```tex
und bestimmen Sie damit die stärkste Linie für Iod, mit $s=\val{s231-ex-i-expo}$
aus Beispiel~\ref{ex-ch23-ele-fc}.
```
Proposed:
```tex
und ermitteln Sie damit die stärkste Linie für Iod ($s=\val{s231-ex-i-expo}$
aus Beispiel~\ref{ex-ch23-ele-fc}).
```
Reason: "Bestimmen Sie … und bestimmen Sie" in one sentence, and the value trails as a "mit" tail.

### ch23_01_solutions.tex

**F38** · Where: ch23_01_solutions.tex:6–8 · Severity: should-fix · Pattern: E
Now:
```tex
das Molekül kommt daher mit zusätzlicher Schwingungsenergie an, in den oberen Niveaus, deren
Wellenfunktionen mit der des Grundzustands überlappen. Vorwiegend im tiefsten Niveau landet es nur,
wenn die beiden Kurven ihre Minima bei nahezu derselben Bindungslänge haben und nahezu dieselbe Form.
```
Proposed:
```tex
das Molekül kommt daher mit zusätzlicher Schwingungsenergie in den oberen Niveaus an, deren
Wellenfunktionen mit der des Grundzustands überlappen. Vorwiegend im tiefsten Niveau landet es nur,
wenn die beiden Kurven nahezu dieselbe Form haben und ihre Minima bei nahezu derselben Bindungslänge liegen.
```
Reason: "an, in den oberen Niveaus" trails after the verb, and "haben und nahezu dieselbe Form" leaves an object after the verb.

**F39** · Where: ch23_01_solutions.tex:13–14 · Severity: suggestion · Pattern: B
Now:
```tex
enthalten sechs Elektronen, eine gerade Zahl, der Zustand
ist also g, ${}^{2}\Pi_\mathrm{g}$.
```
Proposed:
```tex
enthalten sechs Elektronen, also eine gerade Zahl; der Zustand
ist daher g: ${}^{2}\Pi_\mathrm{g}$.
```
Reason: a chain of three comma-joined pieces; the term symbol reads as one more apposition.

**F40** · Where: ch23_01_solutions.tex:17–18 · Severity: suggestion · Pattern: B
Now:
```tex
($2\sigma_\mathrm{u}^2$ und $1\pi_\mathrm{u}^2$), eine gerade Zahl, der Zustand ist also g,
${}^{3}\Sigma_\mathrm{g}^{-}$.
```
Proposed:
```tex
($2\sigma_\mathrm{u}^2$ und $1\pi_\mathrm{u}^2$), also eine gerade Zahl; der Zustand ist daher g:
${}^{3}\Sigma_\mathrm{g}^{-}$.
```
Reason: same chain as F39, in part (b).

**F41** · Where: ch23_01_solutions.tex:53–54 · Severity: suggestion · Pattern: A
Now:
```tex
die Überlappung, aber der Faktor bleibt verschwindend klein, und die Bande bleibt eine lange
Progression
```
Proposed:
```tex
die Überlappung. Der Faktor bleibt aber verschwindend klein, und die Bande ist weiterhin eine lange
Progression
```
Reason: ", aber …, und …" chain with "bleibt … bleibt".

**F42** · Where: ch23_01_solutions.tex:94–95 · Severity: suggestion · Pattern: F
Now:
```tex
Multiplizieren mit $eN_\mathrm{A}$, mit $N_\mathrm{A}=\val{s231-p-na}\times10^{23}\ \mathrm{mol^{-1}}$
(Gl.~\ref{eq-ch00-uni-photon}), ergibt
```
Proposed:
```tex
Multiplizieren mit $eN_\mathrm{A}$ ($N_\mathrm{A}=\val{s231-p-na}\times10^{23}\ \mathrm{mol^{-1}}$,
Gl.~\ref{eq-ch00-uni-photon}) ergibt
```
Reason: "mit …, mit …" twice in different senses between subject and verb.

**F43** · Where: ch23_01_solutions.tex:102–103 · Severity: suggestion · Pattern: B
Now:
```tex
Das Auge sieht deren Mischung, ein
Purpur, ungefähr
```
Proposed:
```tex
Das Auge sieht deren Mischung als
Purpur, ungefähr
```
Reason: two stacked appositions ("ein Purpur, ungefähr die Komplementärfarbe").

**F44** · Where: ch23_01_solutions.tex:154–155 · Severity: suggestion · Pattern: G
Now:
```tex
(b) Der Faktor für $v'+1$ ist $\mathrm{e}^{-s}s^{v'+1}/(v'+1)!$, und die Division durch den Faktor
für $v'$, $\mathrm{e}^{-s}s^{v'}/v'!$, lässt das Verhältnis $s/(v'+1)$ übrig.
```
Proposed:
```tex
(b) Der Faktor für $v'+1$ ist $\mathrm{e}^{-s}s^{v'+1}/(v'+1)!$. Teilen wir ihn durch den Faktor
für $v'$, $\mathrm{e}^{-s}s^{v'}/v'!$, so bleibt das Verhältnis $s/(v'+1)$ übrig.
```
Reason: "die Division durch … lässt … übrig" is nominal; the operation reads better as a verb (§3a).

### ch23_02.tex

**F45** · Where: ch23_02.tex:8–9 · Severity: should-fix · Pattern: C
Now:
```tex
Das grün fluoreszierende Protein (GFP), die Markierung, deren Weg durch eine lebende Zelle
Abschnitt~\ref{sec-ch12-liquids} verfolgt hat, absorbiert blaues Licht und gibt grünes zurück.
```
Proposed:
```tex
Das grün fluoreszierende Protein (GFP) ist die Markierung, deren Weg durch eine lebende Zelle
wir in Abschnitt~\ref{sec-ch12-liquids} verfolgt haben. Es absorbiert blaues Licht und gibt grünes zurück.
```
Reason: in "deren Weg … Abschnitt … verfolgt hat" either masculine noun can be the subject, and the apposition delays the verb by 15 words.

**F46** · Where: ch23_02.tex:12 · Severity: suggestion · Pattern: A
Now:
```tex
\SI{\val{s232-gfp-lem}}{\nano\metre}, und in Wasser emittiert
```
Proposed:
```tex
\SI{\val{s232-gfp-lem}}{\nano\metre}. In Wasser emittiert
```
Reason: the delay is the second observation of the section and deserves its own sentence.

**F47** · Where: ch23_02.tex:14–15 · Severity: suggestion · Pattern: E
Now:
```tex
Meist innerhalb von Pikosekunden
nach der Absorption eines Photons gelangt ein Molekül in das tiefste
```
Proposed:
```tex
Nach der Absorption eines Photons gelangt ein Molekül
meist innerhalb von Pikosekunden in das tiefste
```
Reason: English fronting ("Typically within picoseconds of …"); German puts the known event first.

**F48** · Where: ch23_02.tex:18–20 · Severity: should-fix · Pattern: A
Now:
```tex
Ihre Geschwindigkeitskonstanten legen sowohl die Verzögerung fest als auch den Anteil der
absorbierten Photonen, der wieder herauskommt, und ein Quencher oder ein benachbarter Akzeptor fügt
einen weiteren Weg hinzu,
```
Proposed:
```tex
Ihre Geschwindigkeitskonstanten legen sowohl die Verzögerung als auch den Anteil der
absorbierten Photonen fest, der wieder herauskommt. Ein Quencher oder ein benachbarter Akzeptor fügt
einen weiteren Weg hinzu,
```
Reason: "fest als auch" breaks the verb bracket, and ", und ein Quencher" starts a new subject.

**F49** · Where: ch23_02.tex:67–69 · Severity: should-fix · Pattern: A
Now:
```tex
Der Schritt ändert
den Gesamtspin, was die Regel $\Delta S=0$ für Licht verbietet, und auch die Kräfte, die zwei
Zustände ohne Licht koppeln, wirken auf die Ladungen der Elektronen.
```
Proposed:
```tex
Der Schritt ändert
den Gesamtspin, was die Regel $\Delta S=0$ für Licht verbietet. Auch die Kräfte, über die zwei
Zustände ohne Licht miteinander koppeln, wirken auf die Ladungen der Elektronen.
```
Reason: ", und auch die Kräfte" chains a second argument; "die Kräfte, die zwei Zustände … koppeln" can be read either way.

**F50** · Where: ch23_02.tex:95–96 · Severity: should-fix · Pattern: B
Now:
```tex
Die Emission geht vielmehr vom tiefsten angeregten Zustand
einer gegebenen Multiplizität aus, eine Aussage, die als \term{Kasha-Regel} bekannt ist.
```
Proposed:
```tex
Die Emission geht vielmehr vom tiefsten angeregten Zustand
einer gegebenen Multiplizität aus. Diese Aussage ist als \term{Kasha-Regel} bekannt.
```
Reason: ", eine Aussage, die …" is a trailing apposition after the separable verb.

**F51** · Where: ch23_02.tex:112–113 · Severity: should-fix · Pattern: C
Now:
```tex
unterscheidet, und das senkt das
emittierende Niveau vermutlich weiter.
```
Proposed:
```tex
unterscheidet; diese Umordnung senkt das
emittierende Niveau vermutlich weiter.
```
Reason: after "das angeregte Molekül, dessen …" the "das" first reads as a relative pronoun for "Molekül".

**F52** · Where: ch23_02.tex:113–115 · Severity: should-fix · Pattern: C
Now:
```tex
Die Differenz der beiden Bandenmaxima, in Wellenzahlen
geschrieben als $\tilde{\nu}_\mathrm{abs}-\tilde{\nu}_\mathrm{em}$ (abs für Absorption, em für
Emission), ist die \term{Stokes-Verschiebung}.
```
Proposed:
```tex
Die Differenz der beiden Bandenmaxima ist die \term{Stokes-Verschiebung}; in Wellenzahlen
geschrieben ist sie $\tilde{\nu}_\mathrm{abs}-\tilde{\nu}_\mathrm{em}$ (abs für Absorption, em für
Emission).
```
Reason: a participle phrase with formula and gloss stands between subject and verb.

**F53** · Where: ch23_02.tex:124–128 · Severity: should-fix · Pattern: G
Now:
```tex
Das emittierte Photon trägt \SI{\val{s232-gfp-de}}{\electronvolt} weniger
als das absorbierte, nach Multiplikation mit $eN_\mathrm{A}=\SI{\val{s232-evkj}}{\kilo\joule\per\mole}$
pro Elektronvolt also \SI{\val{s232-gfp-dekj}}{\kilo\joule\per\mole}, etwa das
\val{s232-gfp-dert}-Fache von $RT$, das bei \SI{\val{s232-rt-T}}{\kelvin} den Wert
\SI{\val{s232-rt298}}{\kilo\joule\per\mole} hat.
```
Proposed:
```tex
Das emittierte Photon trägt \SI{\val{s232-gfp-de}}{\electronvolt} weniger
als das absorbierte. Multipliziert mit $eN_\mathrm{A}=\SI{\val{s232-evkj}}{\kilo\joule\per\mole}$
pro Elektronvolt sind das \SI{\val{s232-gfp-dekj}}{\kilo\joule\per\mole}, etwa das
\val{s232-gfp-dert}-Fache von $RT$ (bei \SI{\val{s232-rt-T}}{\kelvin} gleich
\SI{\val{s232-rt298}}{\kilo\joule\per\mole}).
```
Reason: "nach Multiplikation mit" is nominal, and "das" can point to "Fache" or to RT.

**F54** · Where: ch23_02.tex:128–129 · Severity: suggestion · Pattern: E
Now:
```tex
Dieser kleine Verlust ist der ganze Wechsel von Blau
zu Grün vom Anfang des Abschnitts und die erste Hälfte dessen, was das Diagramm erklären sollte.
```
Proposed:
```tex
Dieser kleine Verlust ist der ganze Wechsel von Blau
zu Grün, mit dem der Abschnitt begann, und die erste Hälfte dessen, was das Diagramm erklären sollte.
```
Reason: "Grün vom Anfang des Abschnitts" first reads as green from the start of the section.

**F55** · Where: ch23_02.tex:140–143 · Severity: should-fix · Pattern: C
Now:
```tex
Seine 0--0-Banden in Absorption und Emission, bei \SI{\val{s232-an-a0}}{\nano\metre} und
\SI{\val{s232-an-e0}}{\nano\metre}, fallen innerhalb der $\pm\SI{\val{s232-an-read}}{\nano\metre}$
zusammen, auf die sich die Spektren ablesen lassen, wie es für einen Übergang zwischen denselben
beiden Niveaus sein muss.
```
Proposed:
```tex
Seine 0--0-Banden liegen in Absorption bei \SI{\val{s232-an-a0}}{\nano\metre} und in Emission bei
\SI{\val{s232-an-e0}}{\nano\metre}. Sie fallen innerhalb der Ablesegenauigkeit der Spektren von $\pm\SI{\val{s232-an-read}}{\nano\metre}$
zusammen, wie es für einen Übergang zwischen denselben
beiden Niveaus sein muss.
```
Reason: values between subject and verb, then a relative clause stranded after "zusammen".

**F56** · Where: ch23_02.tex:157–159 · Severity: should-fix · Pattern: B
Now:
```tex
wobei $k_\mathrm{F}$ die Geschwindigkeitskonstante der Fluoreszenz ist, die strahlende
Geschwindigkeitskonstante, und $k_\mathrm{IC}$ und $k_\mathrm{ISC}$ die der inneren Umwandlung und
des Intersystem Crossing sind, alle erster Ordnung.
```
Proposed:
```tex
wobei $k_\mathrm{F}$ die Geschwindigkeitskonstante der Fluoreszenz (die strahlende
Geschwindigkeitskonstante) ist und $k_\mathrm{IC}$ und $k_\mathrm{ISC}$ die der inneren Umwandlung und
des Intersystem Crossing sind; alle sind erster Ordnung.
```
Reason: the name "die strahlende Geschwindigkeitskonstante" trails after the verb and reads as a third item.

**F57** · Where: ch23_02.tex:168 · Severity: suggestion · Pattern: B
Now:
```tex
hat, für die Fluoreszenz $k_\mathrm{F}/
```
Proposed:
```tex
hat; für die Fluoreszenz ist das $k_\mathrm{F}/
```
Reason: the formula hangs as a verbless tail after the relative clause.

**F58** · Where: ch23_02.tex:195–198 · Severity: should-fix · Pattern: B
Now:
```tex
Die
Verzögerung vom Anfang des Abschnitts, \SI{\val{s232-gfp-tau}}{\nano\second} für GFP, ist seine
Lebensdauer $\tau$, die zweite der beiden Beobachtungen, die das Diagramm erklären sollte, und der
Anteil der absorbierten Photonen, der zurückkommt, ist $\Phi_\mathrm{F}$.
```
Proposed:
```tex
Die
zu Beginn des Abschnitts genannte Verzögerung von \SI{\val{s232-gfp-tau}}{\nano\second} für GFP ist seine
Lebensdauer $\tau$; damit erklärt das Diagramm auch die zweite der beiden Beobachtungen. Der
Anteil der absorbierten Photonen, der zurückkommt, ist $\Phi_\mathrm{F}$.
```
Reason: three appositions and a ", und" chain in one sentence of 40 words.

**F59** · Where: ch23_02.tex:236–237 · Severity: should-fix · Pattern: C
Now:
```tex
Anthracen, in Cyclohexan gelöst, eine Referenzverbindung für Lebensdauermessungen,
hat $\Phi_\mathrm{F}=\val{s232-an-phi}$ und
```
Proposed:
```tex
Anthracen ist eine Referenzverbindung für Lebensdauermessungen. In Cyclohexan gelöst
hat es $\Phi_\mathrm{F}=\val{s232-an-phi}$ und
```
Reason: a participle phrase and an apposition stand between subject and verb.

**F60** · Where: ch23_02.tex:247–248 · Severity: suggestion · Pattern: B
Now:
```tex
ist ein
Quencher, Q, und der Vorgang ist die \term{Löschung}
```
Proposed:
```tex
ist ein
Quencher (Q); der Vorgang heißt \term{Löschung}
```
Reason: the bare symbol as an apposition between commas, then ", und".

**F61** · Where: ch23_02.tex:276–278 · Severity: should-fix · Pattern: E
Now:
```tex
Acrylamid löscht die Fluoreszenz der Aminosäure Tryptophan, und
\textit{N}-Acetyl-\textsc{l}-tryptophanamid (NATA), ein kleines Molekül, das den fluoreszierenden Ring
des Tryptophans trägt, dient in Wasser als Modell dafür.
```
Proposed:
```tex
Acrylamid löscht die Fluoreszenz der Aminosäure Tryptophan. Als Modell dafür dient in Wasser
\textit{N}-Acetyl-\textsc{l}-tryptophanamid (NATA), ein kleines Molekül, das den fluoreszierenden Ring
des Tryptophans trägt.
```
Reason: the new compound with its apposition stands before the verb; German puts the known "Modell dafür" first.

**F62** · Where: ch23_02.tex:280 · Severity: suggestion · Pattern: G
Now:
```tex
Division der Steigung durch $\tau_0$ ergibt
```
Proposed:
```tex
Teilen wir die Steigung durch $\tau_0$, so erhalten wir
```
Reason: nominal "Division der Steigung"; the operation reads better as a verb (§3a).

**F63** · Where: ch23_02.tex:329 · Severity: should-fix · Pattern: D
Now:
```tex
und die Geschwindigkeit geht mit ihrem Quadrat; damit ist
```
Proposed:
```tex
und die Geschwindigkeit ist proportional zum Quadrat der Wechselwirkung; damit ist
```
Reason: "geht mit" renders "goes as", and "ihrem" can point to the interaction or to the dipoles.

**F64** · Where: ch23_02.tex:348–349 · Severity: suggestion · Pattern: B
Now:
```tex
Die Literatur bezeichnet die Effizienz oft mit $E$,
einem Buchstaben, den wir der Energie vorbehalten.
```
Proposed:
```tex
In der Literatur heißt die Effizienz oft $E$;
diesen Buchstaben behalten wir der Energie vor.
```
Reason: ", einem Buchstaben, den …" is a trailing apposition.

**F65** · Where: ch23_02.tex:353 · Severity: suggestion · Pattern: D
Now:
```tex
teilt eine Geschwindigkeit, die wie $1/r^6$ geht, durch
```
Proposed:
```tex
teilt eine zu $1/r^6$ proportionale Geschwindigkeit durch
```
Reason: "die wie 1/r⁶ geht" renders "a 1/r⁶ rate"; German says "proportional".

**F66** · Where: ch23_02.tex:363 · Severity: suggestion · Pattern: C
Now:
```tex
Für die Farbstoffe Atto~550 und Atto~647N, an DNA gebunden, ist
```
Proposed:
```tex
Für die an DNA gebundenen Farbstoffe Atto~550 und Atto~647N ist
```
Reason: the participle insertion splits the phrase from its verb.

**F67** · Where: ch23_02.tex:378–379 · Severity: suggestion · Pattern: B
Now:
```tex
von $R_0$, für dieses Paar \val{s232-ru-rlo} bis
\SI{\val{s232-ru-rhi}}{\nano\metre}, auf
```
Proposed:
```tex
von $R_0$ (für dieses Paar \val{s232-ru-rlo} bis
\SI{\val{s232-ru-rhi}}{\nano\metre}) auf
```
Reason: the converted range reads as a parenthesis, not as part of the sentence.

**F68** · Where: ch23_02.tex:400–402 · Severity: should-fix · Pattern: E
Now:
```tex
Für das Paar mit Atto~647N ($R_0=\SI{\val{s232-r0}}{\nano\metre}$)
entspricht nahe $r=R_0$ eine Effizienz zwischen \val{s232-ip-elo} und \val{s232-ip-ehi} nach
Gl.~\ref{eq-ch23-flu-fret} einem Abstand zwischen
```
Proposed:
```tex
Nach Gl.~\ref{eq-ch23-flu-fret} entspricht für das Paar mit Atto~647N ($R_0=\SI{\val{s232-r0}}{\nano\metre}$)
nahe $r=R_0$ eine Effizienz zwischen \val{s232-ip-elo} und \val{s232-ip-ehi}
einem Abstand zwischen
```
Reason: "… und 0,55 nach Gl. 23.x einem Abstand" ties the equation to the number; the source belongs in front.

### ch23_02_practice.tex

**F69** · Where: ch23_02_practice.tex:8–10 · Severity: suggestion · Pattern: F
Now:
```tex
GFP-S65T absorbiert in seinem Absorptionsmaximum Photonen von
\SI{\val{s232-gfp-eabs}}{\electronvolt} und emittiert in seinem Emissionsmaximum Photonen von
\SI{\val{s232-gfp-eem}}{\electronvolt}, mit der Quantenausbeute \val{s232-gfp-phi}.
```
Proposed:
```tex
Im Absorptionsmaximum von GFP-S65T tragen die absorbierten Photonen
\SI{\val{s232-gfp-eabs}}{\electronvolt}, im Emissionsmaximum tragen die emittierten Photonen
\SI{\val{s232-gfp-eem}}{\electronvolt}; die Quantenausbeute beträgt \val{s232-gfp-phi}.
```
Reason: "absorbiert in seinem Absorptionsmaximum", "emittiert in seinem Emissionsmaximum", and the yield trails as a "mit" tail.

**F70** · Where: ch23_02_practice.tex:19–21 · Severity: should-fix · Pattern: C
Now:
```tex
Die Fluoreszenz von NATA in Wasser wird durch Acrylamid mit der
Stern-Volmer-Steigung $k_\mathrm{q}\tau_0=\val{s232-sv-ksv}\ \mathrm{L\,mol^{-1}}$ gelöscht, und seine
Lebensdauer ohne Quencher beträgt
```
Proposed:
```tex
Acrylamid löscht die Fluoreszenz von NATA in Wasser mit der
Stern-Volmer-Steigung $k_\mathrm{q}\tau_0=\val{s232-sv-ksv}\ \mathrm{L\,mol^{-1}}$. Die
Lebensdauer von NATA ohne Quencher beträgt
```
Reason: "seine Lebensdauer" can point to NATA or to Acrylamid (both neuter).

**F71** · Where: ch23_02_practice.tex:27–31 · Severity: should-fix · Pattern: B
Now:
```tex
vergleichen Sie es mit dem Wert für NATA,
$\val{s232-sv-kq-m}\times10^{\val{s232-sv-kq-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$, und mit der
Geschwindigkeitskonstante einer diffusionskontrollierten Reaktion in Wasser bei
\SI{\val{s232-kd-tc}}{\degreeCelsius},
$\val{s232-kd-m}\times10^{\val{s232-kd-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$, und geben Sie an,
```
Proposed:
```tex
vergleichen Sie es mit dem Wert für NATA
($\val{s232-sv-kq-m}\times10^{\val{s232-sv-kq-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$) und mit der
Geschwindigkeitskonstante einer diffusionskontrollierten Reaktion in Wasser
($\val{s232-kd-m}\times10^{\val{s232-kd-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$ bei
\SI{\val{s232-kd-tc}}{\degreeCelsius}), und geben Sie an,
```
Reason: two values between commas read as further items of the list; "°C, 1,1 × 10¹⁰" sets two numbers side by side.

**F72** · Where: ch23_02_practice.tex:44–45 · Severity: suggestion · Pattern: B
Now:
```tex
wächst, eine Zunahme um
\val{s232-p7-pct}\,\%.
```
Proposed:
```tex
wächst, also um
\val{s232-p7-pct}\,\% zunimmt.
```
Reason: ", eine Zunahme um …" is a trailing apposition after the verb.

**F73** · Where: ch23_02_practice.tex:47–48 · Severity: suggestion · Pattern: B
Now:
```tex
konstanten Geschwindigkeit $v_\mathrm{abs}$, einer Stoffmenge pro Volumen- und Zeiteinheit, und
verschwinden
```
Proposed:
```tex
konstanten Geschwindigkeit $v_\mathrm{abs}$ (einer Stoffmenge pro Volumen- und Zeiteinheit) und
verschwinden
```
Reason: the unit gloss between commas reads as a second subject before "und verschwinden".

**F74** · Where: ch23_02_practice.tex:51–53 · Severity: should-fix · Pattern: B
Now:
```tex
(b) Welche
Acrylamidkonzentration lässt ein Viertel der Fluoreszenz der Tryptophane von nativem Spektrin übrig,
mit $k_\mathrm{q}\tau_0=\val{s232-p4-ksv}\ \mathrm{L\,mol^{-1}}$?}
```
Proposed:
```tex
(b) Für die Tryptophane von nativem Spektrin ist
$k_\mathrm{q}\tau_0=\val{s232-p4-ksv}\ \mathrm{L\,mol^{-1}}$. Welche Acrylamidkonzentration lässt ein Viertel
der Fluoreszenz übrig?}
```
Reason: the given value trails after the question as a "mit" tail.

**F75** · Where: ch23_02_practice.tex:57–59 · Severity: should-fix · Pattern: C
Now:
```tex
(b) Nehmen Sie an, dass der Quencher einen Teil des
Fluorophors in einem Komplex bindet, der wie zuvor absorbiert, aber nicht emittiert, und den freien
Teil durch Stöße löscht.
```
Proposed:
```tex
(b) Nehmen Sie an, dass der Quencher einen Teil des
Fluorophors in einem Komplex bindet und den freien
Teil durch Stöße löscht; der Komplex absorbiert wie zuvor, emittiert aber nicht.
```
Reason: "und den freien Teil … löscht" reads as a third verb of the relative clause, with the complex as subject.

**F76** · Where: ch23_02_practice.tex:62–64 · Severity: should-fix · Pattern: E
Now:
```tex
Ein an ein Protein gebundener Donor hat allein die Lebensdauer
\SI{\val{s232-c3-td}}{\nano\second} und \SI{\val{s232-c3-tda}}{\nano\second}, wenn zusätzlich ein
Akzeptor gebunden ist; für das Paar ist
```
Proposed:
```tex
Ein an ein Protein gebundener Donor hat allein die Lebensdauer
\SI{\val{s232-c3-td}}{\nano\second}; ist zusätzlich ein Akzeptor gebunden, beträgt sie
\SI{\val{s232-c3-tda}}{\nano\second}. Für das Paar ist
```
Reason: "allein die Lebensdauer A und B, wenn …" first reads as two lifetimes of the donor alone.

### ch23_02_solutions.tex

**F77** · Where: ch23_02_solutions.tex:25–26 · Severity: should-fix · Pattern: B
Now:
```tex
sinkt die Ausbeute um denselben
Faktor wie die Lebensdauer,
```
Proposed:
```tex
sinkt die Ausbeute um denselben
Faktor wie die Lebensdauer:
```
Reason: after the comma the formula for Φ_F reads as an apposition to "Lebensdauer".

**F78** · Where: ch23_02_solutions.tex:56–57 · Severity: should-fix · Pattern: E
Now:
```tex
aber
die Bewegung leistet zum größten Teil das Acrylamid,
```
Proposed:
```tex
aber
den größten Teil der Bewegung leistet das Acrylamid,
```
Reason: in "die Bewegung leistet … das Acrylamid" either noun can be read as the subject.

**F79** · Where: ch23_02_solutions.tex:77–78 · Severity: suggestion · Pattern: D
Now:
```tex
weiter voneinander entfernt als $R_0$, wie
gefunden.
```
Proposed:
```tex
weiter voneinander entfernt als $R_0$, wie
die Rechnung ergibt.
```
Reason: "wie gefunden" renders "as found".

**F80** · Where: ch23_02_solutions.tex:84–86 · Severity: suggestion · Pattern: F
Now:
```tex
Eine Änderung des Abstands um
\val{s232-p7-pct}\,\% nahe $R_0$ ändert die Effizienz um \val{s232-p7-de}, was sich leicht messen
lässt.
```
Proposed:
```tex
Wächst der Abstand nahe $R_0$ um
\val{s232-p7-pct}\,\%, so ändert sich die Effizienz um \val{s232-p7-de}; das lässt sich leicht
messen.
```
Reason: "Eine Änderung … ändert" repeats the stem, and the subject is nominal.

**F81** · Where: ch23_02_solutions.tex:105–106 · Severity: suggestion · Pattern: B
Now:
```tex
hier ist das Intensitätsverhältnis, \val{s232-c2-ri},
größer als das Verhältnis der Lebensdauern, \val{s232-c2-rt}, also gehen
```
Proposed:
```tex
hier ist das Intensitätsverhältnis (\val{s232-c2-ri})
größer als das Verhältnis der Lebensdauern (\val{s232-c2-rt}); also gehen
```
Reason: values between commas break the comparison; the last one runs into "also gehen".

### ch23_03.tex

**F82** · Where: ch23_03.tex:31–32 · Severity: should-fix · Pattern: C
Now:
```tex
während ein Molekül im
unteren Niveau es absorbiert.
```
Proposed:
```tex
während ein Molekül im
unteren Niveau das vorbeifliegende Photon absorbiert.
```
Reason: "es" can point to the passing photon or to the "zweites Photon" just named.

**F83** · Where: ch23_03.tex:37–38 · Severity: should-fix · Pattern: E
Now:
```tex
Befinden sich mehr Moleküle im oberen Niveau als im unteren, liegt also eine \term{Besetzungsinversion} vor, so läuft
dasselbe Gesetz umgekehrt,
```
Proposed:
```tex
Befinden sich mehr Moleküle im oberen Niveau als im unteren, so liegt eine \term{Besetzungsinversion} vor. Dann läuft
dasselbe Gesetz umgekehrt,
```
Reason: two verb-first conditions in a row before "so"; the definition of the term deserves its own clause.

**F84** · Where: ch23_03.tex:45–47 · Severity: should-fix · Pattern: B
Now:
```tex
Für die rote Linie des Rubins, mit Photonen von \SI{\val{s233-ruby-ev}}{\electronvolt}, beträgt
$k_\mathrm{B}T$ bei \SI{\val{s233-Troom}}{\kelvin} nur \SI{\val{s233-kT-ev}}{\electronvolt}, hier mit
vier signifikanten Stellen angegeben, weil der große Exponent jede Rundung vergrößert.
```
Proposed:
```tex
Die Photonen der roten Rubinlinie tragen \SI{\val{s233-ruby-ev}}{\electronvolt}; die thermische Energie
$k_\mathrm{B}T$ beträgt bei \SI{\val{s233-Troom}}{\kelvin} nur \SI{\val{s233-kT-ev}}{\electronvolt}. Wir geben diesen Wert mit
vier signifikanten Stellen an, weil der große Exponent jede Rundung vergrößert.
```
Reason: a "mit" insertion before the verb and a participle tail after the value.

**F85** · Where: ch23_03.tex:54 · Severity: suggestion · Pattern: A
Now:
```tex
Die einfachste Pumpe wäre intensives Licht beim Laserübergang selbst, und Ratengleichungen zeigen, warum sie versagt.
```
Proposed:
```tex
Die einfachste Pumpe wäre intensives Licht beim Laserübergang selbst. Ratengleichungen zeigen, warum sie versagt.
```
Reason: subjunctive idea and indicative demonstration joined by ", und".

**F86** · Where: ch23_03.tex:67–68 · Severity: suggestion · Pattern: D
Now:
```tex
, so wie der stationäre Zustand von
Gl.~\ref{eq-ch10-mec-ss} bei einem Zwischenprodukt einer Reaktion.
```
Proposed:
```tex
, wie beim stationären Zustand eines Zwischenprodukts einer
Reaktion (Gl.~\ref{eq-ch10-mec-ss}).
```
Reason: the verbless comparison "so wie der stationäre Zustand … bei" renders "just as the steady state … for".

**F87** · Where: ch23_03.tex:77–78 · Severity: suggestion · Pattern: B
Now:
```tex
Eine schwache Pumpe, $k_\mathrm{p}\ll k_{10}$, lässt das Verhältnis nahe bei
$k_\mathrm{p}/k_{10}$, einer kleinen Zahl.
```
Proposed:
```tex
Eine schwache Pumpe ($k_\mathrm{p}\ll k_{10}$) hält das Verhältnis nahe bei
der kleinen Zahl $k_\mathrm{p}/k_{10}$.
```
Reason: a formula apposition before the verb and a value apposition after it.

**F88** · Where: ch23_03.tex:86–87 · Severity: suggestion · Pattern: B
Now:
```tex
hebt die Chromionen von
$\mathrm{Al_2O_3{:}Cr^{3+}}$, mit Chrom(III) dotiertem Aluminiumoxid, aus dem Grundniveau
```
Proposed:
```tex
hebt die Chromionen in
$\mathrm{Al_2O_3{:}Cr^{3+}}$ (mit Chrom(III) dotiertem Aluminiumoxid) aus dem Grundniveau
```
Reason: the gloss between commas interrupts the object; "Chromionen von" a formula is English "of".

**F89** · Where: ch23_03.tex:89–90 · Severity: should-fix · Pattern: B
Now:
```tex
Aus diesen Banden fallen die Ionen innerhalb kurzer Zeit, ohne Licht auszusenden, in ein Niveau, das
viel länger lebt, ein \term{metastabiles Niveau}.
```
Proposed:
```tex
Aus diesen Banden fallen die Ionen innerhalb kurzer Zeit und ohne Licht auszusenden in ein
viel langlebigeres Niveau, ein \term{metastabiles Niveau}.
```
Reason: the defining term is cut off from its noun by the relative clause.

**F90** · Where: ch23_03.tex:93–94 · Severity: suggestion · Pattern: A
Now:
```tex
sodass es das metastabile Niveau nicht leeren kann, und die Schranke
des Zweiniveaufalls gilt nicht mehr.
```
Proposed:
```tex
sodass es das metastabile Niveau nicht leeren kann. Die Schranke
des Zweiniveaufalls gilt damit nicht mehr.
```
Reason: the conclusion of the paragraph is buried at the end of a "sodass … und" chain.

**F91** · Where: ch23_03.tex:134 · Severity: suggestion · Pattern: B
Now:
```tex
Leert sich das untere Laserniveau schneller, als das obere zerfällt, $k_{10}\gg k_{21}$, so enthält
```
Proposed:
```tex
Leert sich das untere Laserniveau schneller, als das obere zerfällt ($k_{10}\gg k_{21}$), so enthält
```
Reason: the formula between commas reads as part of the "als" clause.

**F92** · Where: ch23_03.tex:137–138 · Severity: suggestion · Pattern: B
Now:
```tex
Im stationären Zustand gibt jedes Niveau weiter, was es
erhält, $k_{21}N_2=k_{32}N_3=k_\mathrm{p}N_0$, sodass $N_2=k_\mathrm{p}N_0/k_{21}$ ist.
```
Proposed:
```tex
Im stationären Zustand gibt jedes Niveau weiter, was es
erhält: $k_{21}N_2=k_{32}N_3=k_\mathrm{p}N_0$; daraus folgt $N_2=k_\mathrm{p}N_0/k_{21}$.
```
Reason: the chain of equalities trails after "erhält" as an apposition.

**F93** · Where: ch23_03.tex:147–149 · Severity: should-fix · Pattern: B
Now:
```tex
der Besetzung des oberen,
das Verhältnis, dem es sich beim Füllen der Niveaus nähert; die Inversion besteht also von den ersten
Mikrosekunden an und wächst nur noch.
```
Proposed:
```tex
der Besetzung des oberen;
diesem Verhältnis nähert sich das untere Niveau, während sich die Niveaus füllen. Die Inversion besteht also von den ersten
Mikrosekunden an und wächst nur noch.
```
Reason: ", das Verhältnis, dem es …" trails after the value, and "es" can point to the upper or the lower level.

**F94** · Where: ch23_03.tex:149–150 · Severity: suggestion · Pattern: D
Now:
```tex
Das ist der Anstieg mit anschließendem Abflachen beim
Zwischenprodukt aus Abschnitt~\ref{sec-ch10-sequence}, mit einer Quelle, die nie versiegt.
```
Proposed:
```tex
Das ist der Anstieg mit anschließendem Abflachen, den das
Zwischenprodukt in Abschnitt~\ref{sec-ch10-sequence} zeigt, hier mit einer Quelle, die nie versiegt.
```
Reason: "beim Zwischenprodukt aus Abschnitt …, mit einer Quelle" stacks two prepositional tails.

**F95** · Where: ch23_03.tex:161–162 · Severity: suggestion · Pattern: C
Now:
```tex
mit Geschwindigkeitskonstanten, die gewählt sind, um das
  Verhalten zu zeigen, und nicht die eines bestimmten Lasers sind:
```
Proposed:
```tex
mit Geschwindigkeitskonstanten, die das
  Verhalten zeigen sollen und zu keinem bestimmten Laser gehören:
```
Reason: "die gewählt sind, um …, und nicht die … sind" renders "chosen to … rather than those of".

**F96** · Where: ch23_03.tex:171–173 · Severity: suggestion · Pattern: B
Now:
```tex
Seine Linie verbindet zwei angeregte
Niveaus des Neonatoms, \SI{\val{s233-hene-up-ev}}{\electronvolt} und
\SI{\val{s233-hene-lo-ev}}{\electronvolt} über dem Grundniveau.
```
Proposed:
```tex
Seine Linie verbindet zwei angeregte
Niveaus des Neonatoms, die \SI{\val{s233-hene-up-ev}}{\electronvolt} und
\SI{\val{s233-hene-lo-ev}}{\electronvolt} über dem Grundniveau liegen.
```
Reason: the two energies trail as a verbless apposition.

**F97** · Where: ch23_03.tex:188–190 · Severity: should-fix · Pattern: C
Now:
```tex
braucht jedes rote Photon ein Neonatom, das in das obere Laserniveau gehoben wurde,
\SI{\val{s233-hene-up-ev}}{\electronvolt} über dem Grundniveau, und es trägt davon nur
\SI{\val{s233-hene-ph-ev}}{\electronvolt} fort.
```
Proposed:
```tex
braucht jedes rote Photon ein Neonatom, das in das obere Laserniveau
\SI{\val{s233-hene-up-ev}}{\electronvolt} über dem Grundniveau gehoben wurde; das Photon trägt davon nur
\SI{\val{s233-hene-ph-ev}}{\electronvolt} fort.
```
Reason: the level's energy trails after the verb, and "es" can point to the photon or the neon atom (both neuter).

**F98** · Where: ch23_03.tex:201 · Severity: suggestion · Pattern: D
Now:
```tex
Sie addieren sich, wie interferierende Wellen es tun, und der Strahl
```
Proposed:
```tex
Sie addieren sich wie interferierende Wellen, und der Strahl
```
Reason: "wie … es tun" renders "as … do".

**F99** · Where: ch23_03.tex:207–209 · Severity: should-fix · Pattern: B
Now:
```tex
Die Spiegel verstärken nur die Wellen, bei denen eine
ganze Zahl halber Wellenlängen zwischen sie passt, die stehenden Wellen von
Gl.~\ref{eq-ch13-wav-standing} mit dem Spiegelabstand anstelle der Länge der Saite.
```
Proposed:
```tex
Die Spiegel verstärken nur die Wellen, bei denen eine
ganze Zahl halber Wellenlängen zwischen die Spiegel passt. Das sind die stehenden Wellen von
Gl.~\ref{eq-ch13-wav-standing}, mit dem Spiegelabstand anstelle der Länge der Saite.
```
Reason: the apposition trails after the relative clause, and "zwischen sie" can point to mirrors or waves.

**F100** · Where: ch23_03.tex:209–211 · Severity: should-fix · Pattern: C
Now:
```tex
Die erlaubten
Frequenzen $c/\lambda$ sind dann ganzzahlige Vielfache von $c$, geteilt durch das Doppelte dieses
Abstands, und benachbarte Frequenzen unterscheiden sich um denselben Betrag.
```
Proposed:
```tex
Die erlaubten
Frequenzen $c/\lambda$ sind dann ganzzahlige Vielfache des Quotienten aus $c$ und dem doppelten
Spiegelabstand; benachbarte Frequenzen unterscheiden sich um diesen Betrag.
```
Reason: in "Vielfache von c, geteilt durch …" the reader cannot tell what is divided, the multiples or c.

**F101** · Where: ch23_03.tex:211–212 · Severity: suggestion · Pattern: B
Now:
```tex
Für Spiegel im Abstand
von \SI{\val{s233-cav-L}}{\centi\metre}, eine von uns gewählte Länge, beträgt
```
Proposed:
```tex
Für Spiegel im Abstand
von \SI{\val{s233-cav-L}}{\centi\metre} (eine von uns gewählte Länge) beträgt
```
Reason: the nominative apposition after a dative breaks the case agreement; a parenthesis avoids it.

**F102** · Where: ch23_03.tex:221–222 · Severity: suggestion · Pattern: E
Now:
```tex
Ein schmaler einfarbiger Strahl, der über eine lange Strecke schmal bleibt, ist das, was ein
Barcodescanner über die Striche eines Etiketts führt.
```
Proposed:
```tex
Ein Barcodescanner führt einen schmalen einfarbigen Strahl, der über eine lange Strecke schmal bleibt,
über die Striche eines Etiketts.
```
Reason: "ist das, was" is the English cleft construction.

**F103** · Where: ch23_03.tex:222–223 · Severity: suggestion · Pattern: C
Now:
```tex
Die Kassenscanner der Supermärkte, im Jahr
\val{s233-barcode-year} eingeführt, waren
```
Proposed:
```tex
Die im Jahr
\val{s233-barcode-year} eingeführten Kassenscanner der Supermärkte waren
```
Reason: the participle insertion between subject and verb is English word order.

**F104** · Where: ch23_03.tex:229–230 · Severity: suggestion · Pattern: C
Now:
```tex
Pulse von einigen zehn
Femtosekunden, mit einer anderen Technik erzeugt, verfolgen
```
Proposed:
```tex
Mit einer anderen Technik erzeugte Pulse von einigen zehn
Femtosekunden verfolgen
```
Reason: same participle insertion as F103.

**F105** · Where: ch23_03.tex:231–233 · Severity: suggestion · Pattern: B
Now:
```tex
werden auf dieselbe Weise
gemessen, mit einem kurzen Puls, der die Probe anregt, und einem Detektor, der die abklingende
Emission aufzeichnet.
```
Proposed:
```tex
werden auf dieselbe Weise
gemessen: Ein kurzer Puls regt die Probe an, und ein Detektor zeichnet die abklingende
Emission auf.
```
Reason: the method trails after the verb as a "mit" tail with two relative clauses.

**F106** · Where: ch23_03.tex:245–246 · Severity: suggestion · Pattern: B
Now:
```tex
zählt Ereignisse pro absorbiertem
Photon, bei der Fluoreszenz emittierte Photonen.
```
Proposed:
```tex
zählt Ereignisse pro absorbiertem
Photon; bei der Fluoreszenz sind das emittierte Photonen.
```
Reason: the verbless tail "bei der Fluoreszenz emittierte Photonen" first reads as "photons emitted in fluorescence".

**F107** · Where: ch23_03.tex:265–266 · Severity: should-fix · Pattern: C
Now:
```tex
Ozon, das Licht zwischen
\val{s233-phi-lo} und \SI{\val{s233-phi-hi}}{\nano\metre} absorbiert, spaltet sich in $\mathrm{O_2}$
```
Proposed:
```tex
Absorbiert Ozon Licht zwischen
\val{s233-phi-lo} und \SI{\val{s233-phi-hi}}{\nano\metre}, so spaltet es sich in $\mathrm{O_2}$
```
Reason: "Ozon, das Licht …" first reads as article and noun ("das Licht"), not as a relative pronoun.

**F108** · Where: ch23_03.tex:290–291 · Severity: suggestion · Pattern: E
Now:
```tex
Die Stoffmenge der Photonen aus der gelieferten Energie bestimmen, den absorbierten
Anteil aus der Extinktion und die Atome aus Gl.~\ref{eq-ch23-las-yield}.
```
Proposed:
```tex
Wir bestimmen die Stoffmenge der Photonen aus der gelieferten Energie, den absorbierten
Anteil aus der Extinktion und die Zahl der Atome aus Gl.~\ref{eq-ch23-las-yield}.
```
Reason: the telegraphic infinitive "… bestimmen, den …" renders the English imperative; the other Vorgehen steps are full sentences.

**F109** · Where: ch23_03.tex:329–331 · Severity: should-fix · Pattern: B
Now:
```tex
Ein \term{chemisches Aktinometer}, eine Lösung, deren Photochemie eine gut bekannte Quantenausbeute
hat, wird anstelle der Probe bestrahlt, und das Produkt, das es bildet, liefert $n_\mathrm{ph}$ über
Gl.~\ref{eq-ch23-las-yield}, rückwärts gelesen.
```
Proposed:
```tex
Ein \term{chemisches Aktinometer} ist eine Lösung, deren Photochemie eine gut bekannte Quantenausbeute
hat. Es wird anstelle der Probe bestrahlt; aus dem gebildeten Produkt ergibt sich $n_\mathrm{ph}$, wenn wir
Gl.~\ref{eq-ch23-las-yield} rückwärts lesen.
```
Reason: the definition as an apposition before the verb, a ", und" chain, and a participle tail "rückwärts gelesen".

**F110** · Where: ch23_03.tex:332–333 · Severity: should-fix · Pattern: C
Now:
```tex
so ist die Stoffmenge des Produkts der Probe,
geteilt durch dieses $n_\mathrm{ph}$, ihre Quantenausbeute.
```
Proposed:
```tex
so ist die Quantenausbeute der Probe gleich der Stoffmenge ihres Produkts,
geteilt durch dieses $n_\mathrm{ph}$.
```
Reason: the participle insertion separates subject and predicate, and "ihre" can point to "Probe" or "Stoffmenge".

**F111** · Where: ch23_03.tex:350–351 · Severity: should-fix · Pattern: C
Now:
```tex
(Abschnitt~\ref{sec-ch19-diatomics}), die ein Mol Photonen nur bei Wellenlängen bis
$\lambda=N_\mathrm{A}hc/D_0=\SI{\val{s233-lam-o2}}{\nano\metre}$ liefert, tief im Ultraviolett.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch19-diatomics}). So viel Energie liefert ein Mol Photonen nur bei Wellenlängen bis
$\lambda=N_\mathrm{A}hc/D_0=\SI{\val{s233-lam-o2}}{\nano\metre}$, also tief im Ultraviolett.
```
Reason: in "die ein Mol Photonen … liefert" either can be the subject, and "tief im Ultraviolett" trails after the verb.

**F112** · Where: ch23_03.tex:364–365 · Severity: suggestion · Pattern: B
Now:
```tex
Schritt 4, mit $k=\val{s233-k4-m}\times10^{\val{s233-k4-e}}\ \kcm$ bei
\SI{\val{s233-k4-T}}{\kelvin}, entfernt
```
Proposed:
```tex
Schritt 4 ($k=\val{s233-k4-m}\times10^{\val{s233-k4-e}}\ \kcm$ bei
\SI{\val{s233-k4-T}}{\kelvin}) entfernt
```
Reason: the "mit" insertion between subject and verb reads better as a parenthesis.

**F113** · Where: ch23_03.tex:367–368 · Severity: should-fix · Pattern: D
Now:
```tex
und 4 gleich schnell ablaufen, ein stationärer Zustand im Sinne von
Abschnitt~\ref{sec-ch10-mechanisms}.
```
Proposed:
```tex
und 4 gleich schnell ablaufen; das ist ein stationärer Zustand wie in
Abschnitt~\ref{sec-ch10-mechanisms}.
```
Reason: trailing apposition with the calque "im Sinne von", both named in the role file.

**F114** · Where: ch23_03.tex:368–369 · Severity: should-fix · Pattern: C
Now:
```tex
Das Sonnenlicht liefert daher die freie Enthalpie, die die
Bildung von Ozon aus Sauerstoff erfordert
```
Proposed:
```tex
Das Sonnenlicht liefert daher die freie Enthalpie, die für die
Bildung von Ozon aus Sauerstoff nötig ist
```
Reason: in "die die Bildung … erfordert" both feminine nouns can be the subject.

**F115** · Where: ch23_03.tex:380–381 · Severity: suggestion · Pattern: B
Now:
```tex
, die Fläche, die es
abschattet.
```
Proposed:
```tex
; das ist die vom Molekül
abgeschattete Fläche.
```
Reason: trailing apposition with "die es", which can be read with either word as subject.

**F116** · Where: ch23_03.tex:386–387 · Severity: should-fix · Pattern: C
Now:
```tex
(Abschnitt~\ref{sec-ch03-formation}), genug, um Bindungen in den Molekülen lebender Zellen zu brechen,
falls es sie erreichte.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch03-formation}). Solches Licht könnte Bindungen in den Molekülen lebender Zellen brechen,
falls es die Zellen erreichte.
```
Reason: "genug, um …" trails as a third apposition, and "es" has no neuter noun to point to except "Mol".

**F117** · Where: ch23_03.tex:390 · Severity: suggestion · Pattern: E
Now:
```tex
Auch das Sehen beginnt mit einem photochemischen Schritt, in den Stäbchenzellen der Netzhaut.
```
Proposed:
```tex
Auch das Sehen beginnt mit einem photochemischen Schritt, und zwar in den Stäbchenzellen der Netzhaut.
```
Reason: the place trails after the comma without a link word.

**F118** · Where: ch23_03.tex:390–392 · Severity: should-fix · Pattern: B
Now:
```tex
Dort
enthält das Pigment Rhodopsin ein Molekül Retinal, dessen Kette an einer Doppelbindung geknickt ist,
die 11-\textit{cis}-Form.
```
Proposed:
```tex
Dort
enthält das Pigment Rhodopsin ein Molekül Retinal in der 11-\textit{cis}-Form, dessen Kette an einer
Doppelbindung geknickt ist.
```
Reason: "die 11-cis-Form" after the relative clause first reads as an apposition to "Doppelbindung".

**F119** · Where: ch23_03.tex:400–402 · Severity: should-fix · Pattern: E
Now:
```tex
Die Verdrillung wartet nicht darauf,
dass das angeregte Molekül relaxiert, wie es die Emission nach der Kasha-Regel tut
(Abschnitt~\ref{sec-ch23-fluorescence}), sondern ist innerhalb von etwa
```
Proposed:
```tex
Anders als die Emission nach der Kasha-Regel (Abschnitt~\ref{sec-ch23-fluorescence})
wartet die Verdrillung nicht darauf, dass das angeregte Molekül relaxiert, sondern ist
innerhalb von etwa
```
Reason: "wie es die Emission … tut" can be read as the emission relaxing the molecule; the contrast belongs in front.

### ch23_03_practice.tex

**F120** · Where: ch23_03_practice.tex:17–18 · Severity: should-fix · Pattern: B
Now:
```tex
Puls \SI{\val{s233-p2-E}}{\joule} Licht bei \SI{\val{s233-ruby-nm}}{\nano\metre}, ein für diese
Aufgabe gewählter Wert.
```
Proposed:
```tex
Puls \SI{\val{s233-p2-E}}{\joule} Licht bei \SI{\val{s233-ruby-nm}}{\nano\metre}; die Pulsenergie ist für diese
Aufgabe gewählt.
```
Reason: the trailing apposition attaches to the nearer value, the ruby wavelength, which is not chosen (see "For OS").

**F121** · Where: ch23_03_practice.tex:39–42 · Severity: should-fix · Pattern: C
Now:
```tex
In einem Labor für Sehforschung wird eine gerührte
Rhodopsinlösung, deren Extinktion bei \SI{\val{s233-rh-nm}}{\nano\metre} den Wert \val{s233-pm-A} hat,
\SI{\val{s233-pm-t}}{\second} lang mit \SI{\val{s233-pm-P}}{\micro\watt} Licht dieser Wellenlänge
bestrahlt, kurz genug, dass sich die Extinktion kaum ändert.
```
Proposed:
```tex
In einem Labor für Sehforschung bestrahlt man eine gerührte
Rhodopsinlösung, deren Extinktion bei \SI{\val{s233-rh-nm}}{\nano\metre} den Wert \val{s233-pm-A} hat,
\SI{\val{s233-pm-t}}{\second} lang mit \SI{\val{s233-pm-P}}{\micro\watt} Licht dieser Wellenlänge.
Die Zeit ist so kurz, dass sich die Extinktion kaum ändert.
```
Reason: the passive bracket "wird … bestrahlt" spans 30 words, and "kurz genug" trails after it.

**F122** · Where: ch23_03_practice.tex:53–54 · Severity: suggestion · Pattern: E
Now:
```tex
und eine Ozonschicht lässt den Anteil e hoch minus dem Produkt aus $\sigma$ und der Zahl der Moleküle
in der Schicht pro $\mathrm{cm^2}$ durch.
```
Proposed:
```tex
und der Anteil, den eine Ozonschicht durchlässt, ist e hoch minus dem Produkt aus $\sigma$ und der Zahl der
Moleküle in der Schicht pro $\mathrm{cm^2}$.
```
Reason: the separable "lässt … durch" spans the whole spoken formula.

**F123** · Where: ch23_03_practice.tex:58–64 · Severity: should-fix · Pattern: C
Now:
```tex
In Luft bei \SI{\val{s233-p7-p}}{\kilo\pascal} und
\SI{\val{s233-p7-T}}{\kelvin}, Bedingungen, die der Stratosphäre ähneln sollen, wird ein
Sauerstoffatom, das in Schritt 1 des Chapman-Zyklus entsteht, vor allem durch Schritt 2,
$\mathrm{O}+\mathrm{O_2}+\mathrm{M}$, entfernt, mit
$k=k_{300}(T/\val{s233-p7-Tref}\ \mathrm{K})^{\val{s233-p7-n}}$ und
$k_{300}=\val{s233-p7-k300-m}\times10^{\val{s233-p7-k300-e}}\ \kcmsechs$ für
$\mathrm{M}=\mathrm{N_2}$.
```
Proposed:
```tex
Ein Sauerstoffatom, das in Schritt 1 des Chapman-Zyklus entsteht, wird in Luft bei
\SI{\val{s233-p7-p}}{\kilo\pascal} und \SI{\val{s233-p7-T}}{\kelvin} (Bedingungen, die der Stratosphäre
ähneln sollen) vor allem durch Schritt 2 ($\mathrm{O}+\mathrm{O_2}+\mathrm{M}$) entfernt. Für
$\mathrm{M}=\mathrm{N_2}$ gilt
$k=k_{300}(T/\val{s233-p7-Tref}\ \mathrm{K})^{\val{s233-p7-n}}$ mit
$k_{300}=\val{s233-p7-k300-m}\times10^{\val{s233-p7-k300-e}}\ \kcmsechs$.
```
Reason: two appositions and a relative clause inside the passive bracket, then a "mit … für" tail of formulas.

**F124** · Where: ch23_03_practice.tex:77–81 · Severity: should-fix · Pattern: C
Now:
```tex
Eine gerührte Rhodopsinlösung,
$\val{s233-c2-c-m}\times10^{\val{s233-c2-c-e}}\ \mathrm{mol\,L^{-1}}$ und
\SI{\val{s233-c2-V}}{\milli\litre} in einer Küvette der Schichtdicke
\SI{\val{s233-ex-l}}{\centi\metre}, wird durch \SI{\val{s233-c2-P}}{\micro\watt} Licht bei
\SI{\val{s233-rh-nm}}{\nano\metre} gebleicht, das die Küvette ausfüllt.
```
Proposed:
```tex
Eine Küvette der Schichtdicke \SI{\val{s233-ex-l}}{\centi\metre} enthält
\SI{\val{s233-c2-V}}{\milli\litre} einer gerührten Rhodopsinlösung der Konzentration
$\val{s233-c2-c-m}\times10^{\val{s233-c2-c-e}}\ \mathrm{mol\,L^{-1}}$. Licht von
\SI{\val{s233-c2-P}}{\micro\watt} bei \SI{\val{s233-rh-nm}}{\nano\metre} füllt die Küvette aus und
bleicht das Pigment.
```
Reason: three values between subject and verb, and in "das die Küvette ausfüllt" either noun can be the subject.

### ch23_03_solutions.tex

**F125** · Where: ch23_03_solutions.tex:10–12 · Severity: should-fix · Pattern: E
Now:
```tex
beträgt die thermische
Energie bei \SI{\val{s233-Troom}}{\kelvin} $k_\mathrm{B}T=\SI{\val{s233-kT-ev}}{\electronvolt}$,
mit vier signifikanten Stellen, weil der Exponent groß ist.
```
Proposed:
```tex
hat die thermische
Energie $k_\mathrm{B}T$ bei \SI{\val{s233-Troom}}{\kelvin} den Wert \SI{\val{s233-kT-ev}}{\electronvolt};
wir geben ihn mit vier signifikanten Stellen an, weil der Exponent groß ist.
```
Reason: "bei 298 K k_BT = …" sets a value and a formula side by side (§3a), and the symbol stands away from its noun.

**F126** · Where: ch23_03_solutions.tex:41–44 · Severity: suggestion · Pattern: D
Now:
```tex
(b) Photonenenergien gehen wie
$1/\lambda$; ein Laserphoton trägt also höchstens den Anteil
$\val{s233-p2-pump}/\val{s233-ruby-nm}=\val{s233-p2-frac}$ der Energie des Pumpphotons, das es
gespeist hat.
```
Proposed:
```tex
(b) Photonenenergien sind proportional zu
$1/\lambda$; ein Laserphoton trägt also höchstens den Anteil
$\val{s233-p2-pump}/\val{s233-ruby-nm}=\val{s233-p2-frac}$ der Energie des Pumpphotons, aus dem es
stammt.
```
Reason: "gehen wie" renders "go as", and "das es gespeist hat" can be read with either photon as subject.

**F127** · Where: ch23_03_solutions.tex:132–133 · Severity: suggestion · Pattern: E
Now:
```tex
\ \mathrm{cm^{-3}}$, nachdem das Ergebnis in
$\mathrm{m^{-3}}$ durch $10^{6}$ geteilt wurde, und
```
Proposed:
```tex
\ \mathrm{cm^{-3}}$ (das Ergebnis in
$\mathrm{m^{-3}}$, geteilt durch $10^{6}$), und
```
Reason: the "nachdem" clause reports a conversion step after the result, in English order.

**F128** · Where: ch23_03_solutions.tex:137–138 · Severity: suggestion · Pattern: B
Now:
```tex
Die Geschwindigkeit des Verlusts an O
ist $k[\mathrm{M}][\mathrm{O_2}][\mathrm{O}]$, erster Ordnung in O mit
```
Proposed:
```tex
Die Geschwindigkeit des Verlusts an O
ist $k[\mathrm{M}][\mathrm{O_2}][\mathrm{O}]$; sie ist erster Ordnung in O mit
```
Reason: "erster Ordnung in O" trails as a verbless apposition to the formula.

**F129** · Where: ch23_03_solutions.tex:155–158 · Severity: should-fix · Pattern: A
Now:
```tex
Der Dreiniveaulaser muss dagegen mehr als die Hälfte aller Ionen angeregt halten, und weil
jedes mit $k_{10}$ zerfällt, muss die Pumpe pro Volumen- und Zeiteinheit mindestens $k_{10}N/2$
absorbierte Photonen liefern, mit $N=N_0+N_1$ als Zahl der Ionen pro Volumeneinheit, nur um das
Einsetzen der Inversion zu erreichen; deshalb braucht der Rubin einen intensiven Blitz.
```
Proposed:
```tex
Der Dreiniveaulaser muss dagegen mehr als die Hälfte aller Ionen angeregt halten. Weil
jedes mit $k_{10}$ zerfällt, muss die Pumpe pro Volumen- und Zeiteinheit mindestens $k_{10}N/2$
absorbierte Photonen liefern, nur um das Einsetzen der Inversion zu erreichen; dabei ist
$N=N_0+N_1$ die Zahl der Ionen pro Volumeneinheit. Deshalb braucht der Rubin einen intensiven Blitz.
```
Reason: a 60-word chain with a "mit" definition inserted before the purpose clause.

**F130** · Where: ch23_03_solutions.tex:169–170 · Severity: suggestion · Pattern: D
Now:
```tex
nimmt seine
Stoffmenge $n$ daher ab wie $\mathrm{d}n/\mathrm{d}t=
```
Proposed:
```tex
gilt daher für seine
Stoffmenge $n$: $\mathrm{d}n/\mathrm{d}t=
```
Reason: "nimmt ab wie" renders "decreases as" before an equation; the separable verb strands "ab".

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 7 | 9 | 16 |
| B trailing appositions, formulas or values misplaced (§3c) | 19 | 24 | 43 |
| C nested relatives, participle insertions, ambiguous pronouns | 25 | 7 | 32 |
| D calques | 5 | 9 | 14 |
| E English information order | 8 | 8 | 16 |
| F same stem twice | 0 | 5 | 5 |
| G nominal style | 1 | 3 | 4 |
| **Total** | **65** | **65** | **130** |

By file (should-fix / suggestion): opener 1/1; 23.1 16/14, practice 3/2, solutions 1/6; 23.2 14/10, practice 5/3,
solutions 2/3; 23.3 17/21, practice 4/1, solutions 2/4.

Paragraphs: 176 units (prose blocks of the three sections and the opener, each figure, table and box counted as one
block, and each practice item and solution counted once; counted by script). 56 contain at least one should-fix:
**31.8 %**. With suggestions, 96 units (54.5 %) carry a flag.

Pronouns: 25 flags (F6, F21, F31, F35, F45, F49, F51, F53, F63, F70, F75, F78, F82, F93, F97, F99, F107, F110,
F111, F114, F115, F116, F119, F124, F126) resolve a pronoun that can point to two nouns or be read as subject or
object, or (F107) a relative "das" that first reads as an article. No proposal introduces such a pronoun; where one
was needed, the noun is repeated ("das vorbeifliegende Photon", "das Photon", "der Chromophor", "die Zellen").

Checks by script: all 130 **Now** strings occur exactly once in their file (read in text mode); every `\val`, `\SI`,
`\ref`, `\term` and brace count is the same in **Now** and **Proposed**; the digit runs are identical except in F25,
which drops a repeated `$\mathrm{N_2^+}$`.

Not flagged on purpose: locked terms and their exceptions (Ratengleichung, Quencher, Intersystem Crossing, Extinktion),
the book's "wir"/"Sie" register and "man" in practice statements, short "die die" relatives that read normally, the
fragment style of figure captions, and sentences I would merely phrase differently.

Noticed outside the fluency remit (not flags): `ch23_02_solutions.tex:125` types "Das 0,9- und das 1,1-Fache"; the
English has the same typed "0.9 and 1.1 times" (`book/src/ch23_02_solutions.tex:116`), so it belongs to the English
2.1 list (CLAUDE.md rule 1). The English "with the same reason" (`book/src/ch23_01.tex:96`, behind F12) reads oddly
in English too.

## Verdict

Chapter 23 is correct, terminologically clean German, but it reads more like a translation than Chapter 10 did:
about one paragraph in three has a should-fix (Chapter 10: one in six). The two dominant faults are English placement
of appositions, values and formulas after the verb or away from their noun (§3c, a third of the flags), and
pronouns or participle insertions that leave the reader unsure which noun is meant (a quarter). 23.1 and 23.3, with
their many values and definitions, carry most of the weight; the worked examples, math notes and most solutions read
naturally, while the practice statements tend to pack given values as appositions.

## For OS

1. F120 (`ch23_03_practice.tex:17–18`): the English is itself ambiguous ("delivers … of light at [the ruby wavelength]
   in each pulse, a value chosen for this item"). The proposal reads the chosen value as the pulse energy, because the ruby
   wavelength is a physical constant of the laser. Please confirm.

Every other proposal was checked against `book/src/ch23_*.tex` and keeps all statements, conditions, signs and
numbers. A few rewrites add a single connective that the English carries by word order: "außerdem" (F10), "damit"
(F58, F90), "also" (F111), "hier" (F94), "dabei" (F129); "Der Chromophor" (F28) and "das Photon" (F97) repeat a noun
instead of a pronoun.
