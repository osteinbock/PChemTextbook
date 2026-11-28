# Fluency flags, Chapter 21 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, version 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`)
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md` (sections A, D, E, G, H, I; B and C are the thermodynamics and
  kinetics rows), `translations/de/checks/ch10/fluency_sample_os.md` (the pronoun rule), CLAUDE.md rules 1–3
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch21_opener.tex`,
  `ch21_01.tex` … `ch21_03.tex`, `ch21_01_practice.tex` … `ch21_03_practice.tex`, `ch21_01_solutions.tex` …
  `ch21_03_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script, files read in text mode;
  `ch21_01_practice.tex` is CRLF, the others LF). Every macro, `\val`, `\SI`, `\ref`, `\term` and math is kept; no
  number is typed (checked by script: the multiset of macros and digits is the same in Now and Proposed).
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains, and relative pronouns that can be read two ways
  ("die die"; OS's pronoun rule of 2026-11-24); (D) calques; (E) English information order; (F) the same stem or
  word twice; (G) nominal style.
- Every Proposed was checked against the pronoun rule: no new relative pronoun can point to two nouns or be read as
  subject and object. Several flags remove such pronouns that the translation already has (F65, F74, F86, F87,
  F89, F91, F95, F96, F99, F105, F108, F110, F113, F116).

## Flags

### ch21_opener.tex

**F1** · Where: ch21_opener.tex:5–6 · Severity: suggestion · Pattern: C
Now:
```tex
{Kohlenstoffdioxid hat kein Dipolmoment, während Schwefeldioxid, gewinkelt wie Wasser, eines von
\val{s211-mu-so2}~Debye hat.
```
Proposed:
```tex
{Kohlenstoffdioxid hat kein Dipolmoment, das wie Wasser gewinkelte Schwefeldioxid dagegen eines von
\val{s211-mu-so2}~Debye.
```
Reason: the participle insertion "gewinkelt wie Wasser" separates subject and verb in the book's first sentence.

**F2** · Where: ch21_opener.tex:8 · Severity: suggestion · Pattern: D
Now:
```tex
der Gestalt des jeweiligen Moleküls, bevor irgendeine Energie berechnet ist.
```
Proposed:
```tex
der Gestalt des jeweiligen Moleküls, noch bevor wir irgendeine Energie berechnen.
```
Reason: "bevor … berechnet ist" renders "before any energy is calculated" as a state passive.

### ch21_01.tex

**F3** · Where: ch21_01.tex:10 · Severity: suggestion · Pattern: D
Now:
```tex
und ist polar im Sinne von Abschnitt~\ref{sec-ch19-polar}.
```
Proposed:
```tex
und ist polar (Abschnitt~\ref{sec-ch19-polar}).
```
Reason: "im Sinne von Abschnitt" is the calque of "in the sense of Section" the role file names.

**F4** · Where: ch21_01.tex:12–13 · Severity: suggestion · Pattern: A
Now:
```tex
Kohlenstoffdioxid ist linear, seine beiden Bindungen zeigen in entgegengesetzte
Richtungen, sodass die eine Bindung jeden Dipol aufhebt, den die andere erzeugt.
```
Proposed:
```tex
Kohlenstoffdioxid ist linear: Seine beiden Bindungen zeigen in entgegengesetzte
Richtungen, sodass die eine Bindung jeden Dipol aufhebt, den die andere erzeugt.
```
Reason: two main clauses joined by a bare comma; the colon tells the reader that the second explains the first.

**F5** · Where: ch21_01.tex:17–19 · Severity: should-fix · Pattern: A
Now:
```tex
Diese Überlegung gelingt bei drei Atomen, die wir auf eine Seite zeichnen können, aber sie beruht
darauf, die Bindungsdipole zu zeichnen und zu addieren, und das wird bei größeren Molekülen bald zum
Raten.
```
Proposed:
```tex
Diese Überlegung gelingt bei drei Atomen, die wir auf eine Seite zeichnen können. Sie beruht aber
darauf, die Bindungsdipole zu zeichnen und zu addieren, und bei größeren Molekülen wird das bald zum
Raten.
```
Reason: ", aber …, und das" chains three clauses, and "das" must be traced back across two of them.

**F6** · Where: ch21_01.tex:22 · Severity: suggestion · Pattern: D
Now:
```tex
festen Namen, und wenige Ja-Nein-Fragen führen zu ihm.
```
Proposed:
```tex
festen Namen, den wenige Ja-Nein-Fragen ermitteln.
```
Reason: "führen zu ihm" renders "find the name"; "zu ihm" for a thing is stiff ("den" can only be the object).

**F7** · Where: ch21_01.tex:22–24 · Severity: suggestion · Pattern: E
Now:
```tex
Der Name entscheidet dann, ob das Molekül ein
Dipolmoment tragen kann und ob es in zwei spiegelbildlichen Formen vorkommen kann, bevor irgendeine
Energie berechnet ist.
```
Proposed:
```tex
Der Name entscheidet dann, noch bevor wir
irgendeine Energie berechnen, ob das Molekül ein Dipolmoment tragen und ob es in zwei
spiegelbildlichen Formen vorkommen kann.
```
Reason: the time clause trails after two "ob" clauses and seems to belong to the second; "kann … kann".

**F8** · Where: ch21_01.tex:33–34 · Severity: should-fix · Pattern: B
Now:
```tex
Zu jeder Operation gehört ein geometrisches Gebilde, das dabei an seinem Ort bleibt,
eine Gerade, eine Ebene oder ein Punkt, und dieses Gebilde ist das \term{Symmetrieelement}.
```
Proposed:
```tex
Zu jeder Operation gehört ein geometrisches Gebilde, das dabei an seinem Ort bleibt:
eine Gerade, eine Ebene oder ein Punkt. Dieses Gebilde ist das \term{Symmetrieelement}.
```
Reason: a trailing apposition after the relative clause, then ", und" carries the definition.

**F9** · Where: ch21_01.tex:39 · Severity: suggestion · Pattern: D
Now:
```tex
\term{Identität}, geschrieben $E$, scheint leer, spielt aber dieselbe Rolle wie die Zahl 1 bei der
```
Proposed:
```tex
\term{Identität}, geschrieben $E$, scheint nichts zu bewirken, spielt aber dieselbe Rolle wie die Zahl 1 bei der
```
Reason: "scheint leer" renders "seems empty"; a German reader does not call an operation empty.

**F10** · Where: ch21_01.tex:46–47 · Severity: should-fix · Pattern: B
Now:
```tex
halbe Drehung des Wassers ist $C_2$, die Operation, mit der Abschnitt~\ref{sec-ch20-hybrids} ein
a-Orbital von einem b-Orbital unterschied.
```
Proposed:
```tex
halbe Drehung des Wassers ist $C_2$; mit dieser Operation unterschied Abschnitt~\ref{sec-ch20-hybrids} ein
a-Orbital von einem b-Orbital.
```
Reason: ", die Operation, mit der" is the trailing apposition of the role file.

**F11** · Where: ch21_01.tex:49–50 · Severity: should-fix · Pattern: B
Now:
```tex
Operationen, $C_3$ um eine Drittelumdrehung und $C_3^2$ um zwei Drittel, während dreimaliges Anwenden
von $C_3$, also $C_3^3$, jedes Atom an seinen Ausgangsort zurückbringt und gleich $E$ ist.
```
Proposed:
```tex
Operationen: $C_3$ um eine Drittelumdrehung und $C_3^2$ um zwei Drittel. Dreimaliges Anwenden
von $C_3$ ($C_3^3$) bringt dagegen jedes Atom an seinen Ausgangsort zurück und ist gleich $E$.
```
Reason: an apposition list, then a "während" clause with a second apposition; its verb comes after 15 words.

**F12** · Where: ch21_01.tex:55 · Severity: suggestion · Pattern: B
Now:
```tex
Ebene, und die Operation, eine Spiegelung, wird $\sigma$ geschrieben.
```
Proposed:
```tex
Ebene. Die zugehörige Operation heißt Spiegelung und wird $\sigma$ geschrieben.
```
Reason: ", eine Spiegelung," is an English apposition inside the subject.

**F13** · Where: ch21_01.tex:56–58 · Severity: suggestion · Pattern: B
Now:
```tex
Eine vertikale Ebene, $\sigma_\mathrm{v}$, enthält die Achse, und eine
horizontale Ebene, $\sigma_\mathrm{h}$, steht senkrecht auf ihr. Eine diedrische Ebene,
$\sigma_\mathrm{d}$, enthält
```
Proposed:
```tex
Eine vertikale Ebene $\sigma_\mathrm{v}$ enthält die Achse, und eine
horizontale Ebene $\sigma_\mathrm{h}$ steht senkrecht auf ihr. Eine diedrische Ebene
$\sigma_\mathrm{d}$ enthält
```
Reason: symbols set off by commas are English appositions; at their noun they need no commas (§3c).

**F14** · Where: ch21_01.tex:65–66 · Severity: suggestion · Pattern: A
Now:
```tex
Zwei Ebenen, die beide die $z$-Achse enthalten, brauchen Namen, die sie unterscheiden, und für
Moleküle mit der Symmetrie des Wassers verwendet dieses Buch durchgehend eine einzige Wahl der Achsen.
```
Proposed:
```tex
Zwei Ebenen, die beide die $z$-Achse enthalten, brauchen Namen, die sie unterscheiden. Für
Moleküle mit der Symmetrie des Wassers verwendet dieses Buch durchgehend eine einzige Wahl der Achsen.
```
Reason: the book's convention is a new statement, not a continuation of the naming problem.

**F15** · Where: ch21_01.tex:69 · Severity: suggestion · Pattern: B
Now:
```tex
Molekülebene ist $\sigma_\mathrm{v}'(yz)$, zur Unterscheidung mit einem Strich versehen
```
Proposed:
```tex
Molekülebene erhält zur Unterscheidung einen Strich: $\sigma_\mathrm{v}'(yz)$
```
Reason: the trailing participle "zur Unterscheidung mit einem Strich versehen" is an English afterthought.

**F16** · Where: ch21_01.tex:71–72 · Severity: suggestion · Pattern: A
Now:
```tex
denen jede die $C_3$-Achse und eine N--H-Bindung enthält (Abbildung~\ref{fig-ch21-pgr-elements}b),
und seine Drehung $C_3$ überführt jede dieser Ebenen in die nächste.
```
Proposed:
```tex
denen jede die $C_3$-Achse und eine N--H-Bindung enthält (Abbildung~\ref{fig-ch21-pgr-elements}b).
Seine Drehung $C_3$ überführt jede dieser Ebenen in die nächste.
```
Reason: ", und" after a relative clause and a figure reference starts a new fact.

**F17** · Where: ch21_01.tex:86–88 · Severity: suggestion · Pattern: B
Now:
```tex
Die \term{Inversion}, $i$, bringt jeden Punkt $(x,y,z)$ durch ein \term{Inversionszentrum}
(Symmetriezentrum) im Ursprung nach $(-x,-y,-z)$, an den Punkt im gleichen Abstand auf der
gegenüberliegenden Seite.
```
Proposed:
```tex
Die \term{Inversion} $i$ bringt jeden Punkt $(x,y,z)$ durch ein \term{Inversionszentrum}
(Symmetriezentrum) im Ursprung nach $(-x,-y,-z)$, also an den Punkt im gleichen Abstand auf der
gegenüberliegenden Seite.
```
Reason: comma apposition of the symbol, and a second "an"-phrase that reads as another destination.

**F18** · Where: ch21_01.tex:92–93 · Severity: suggestion · Pattern: B
Now:
```tex
Kohlenstoffdioxid hat eines, an seinem
Kohlenstoffatom.
```
Proposed:
```tex
Kohlenstoffdioxid hat eines, und zwar an seinem
Kohlenstoffatom.
```
Reason: the bare trailing place phrase is English word order.

**F19** · Where: ch21_01.tex:110–111 · Severity: should-fix · Pattern: E
Now:
```tex
Vierteldrehung um eine Achse, die zwei H--C--H-Winkel halbiert, bringt seine Wasserstoffatome an
Stellen, an denen keine waren, und ebenso eine Spiegelung an der Ebene senkrecht zu dieser Achse.
```
Proposed:
```tex
Vierteldrehung um eine Achse, die zwei H--C--H-Winkel halbiert, bringt seine Wasserstoffatome an
Stellen, an denen keine waren; dasselbe gilt für eine Spiegelung an der Ebene senkrecht zu dieser Achse.
```
Reason: the second subject trails after the verb ("und ebenso eine Spiegelung", English "and so does").

**F20** · Where: ch21_01.tex:113 · Severity: suggestion · Pattern: A
Now:
```tex
anderes war, und Methan hat \val{s211-ch4-s4axes-w} solche $S_4$-Achsen.
```
Proposed:
```tex
anderes war. Methan hat \val{s211-ch4-s4axes-w} solche $S_4$-Achsen.
```
Reason: the count of axes is a new fact, not a consequence.

**F21** · Where: ch21_01.tex:138–139 · Severity: suggestion · Pattern: B
Now:
```tex
  die Koordinatenänderungen der beiden Operationen nacheinander angewandt wurden, für $C_2$ die
  Änderung von $(x,y,z)$ nach $(-x,-y,z)$.}
```
Proposed:
```tex
  die Koordinatenänderungen der beiden Operationen nacheinander angewandt wurden (für $C_2$ die
  Änderung von $(x,y,z)$ nach $(-x,-y,z)$).}
```
Reason: a verbless trailing example after the subordinate clause.

**F22** · Where: ch21_01.tex:159 · Severity: suggestion · Pattern: B
Now:
```tex
Operationen des Wassers zusammen, jedes auf dieselbe Weise gefunden.
```
Proposed:
```tex
Operationen des Wassers zusammen; jedes wurde auf dieselbe Weise gefunden.
```
Reason: the trailing participle phrase is an English absolute construction.

**F23** · Where: ch21_01.tex:161–162 · Severity: suggestion · Pattern: C
Now:
```tex
Diagonalen steht durchweg $E$, denn jede Operation des Wassers bringt das Molekül, zweimal
ausgeführt, in seine Ausgangslage zurück.
```
Proposed:
```tex
Diagonalen steht durchweg $E$, denn zweimal ausgeführt bringt jede Operation des Wassers das
Molekül in seine Ausgangslage zurück.
```
Reason: "zweimal ausgeführt" between object and verb seems to describe the molecule.

**F24** · Where: ch21_01.tex:165–167 · Severity: suggestion · Pattern: A
Now:
```tex
Eine \term{Gruppe} ist eine Menge mit einer Vorschrift, die je zwei ihrer Elemente verknüpft, und
diese Vorschrift erfüllt vier Bedingungen, von denen drei in Tabelle~\ref{tab-ch21-pgr-c2v} zu sehen
sind.
```
Proposed:
```tex
Eine \term{Gruppe} ist eine Menge mit einer Vorschrift, die je zwei ihrer Elemente verknüpft.
Diese Vorschrift erfüllt vier Bedingungen, von denen drei in Tabelle~\ref{tab-ch21-pgr-c2v} zu sehen
sind.
```
Reason: the definition and the four conditions are two statements.

**F25** · Where: ch21_01.tex:170–171 · Severity: suggestion · Pattern: C
Now:
```tex
Die Elemente müssen nicht kommutieren, auch wenn die des Wassers es tun,
was die Tabelle symmetrisch zu ihrer Diagonalen macht.
```
Proposed:
```tex
Die Elemente müssen nicht kommutieren, auch wenn die des Wassers es tun;
deshalb ist die Tabelle symmetrisch zu ihrer Diagonalen.
```
Reason: "was" can refer to the main clause ("müssen nicht kommutieren") instead of water's commuting.

**F26** · Where: ch21_01.tex:185–187 · Severity: should-fix · Pattern: B
Now:
```tex
Die Symmetrieoperationen eines Moleküls bilden also eine Gruppe, seine \term{Punktgruppe}, so
genannt, weil jede Operation mindestens einen Punkt des Moleküls, seinen Schwerpunkt, an seinem Ort
lässt.
```
Proposed:
```tex
Die Symmetrieoperationen eines Moleküls bilden also eine Gruppe, seine \term{Punktgruppe}. Sie heißt
so, weil jede Operation mindestens einen Punkt des Moleküls an seinem Ort lässt, nämlich seinen
Schwerpunkt.
```
Reason: three appositions in one sentence ("seine Punktgruppe, so genannt, …, seinen Schwerpunkt,").

**F27** · Where: ch21_01.tex:190–193 · Severity: suggestion · Pattern: C
Now:
```tex
Eine
Spiegelung an der Ebene durch ein Wasserstoffatom, gefolgt von $C_3$, ist gleich einer Spiegelung an
einer zweiten Ebene, während $C_3$, gefolgt von derselben Spiegelung, gleich einer Spiegelung an der
dritten ist (\ref{chl-ch21-pgr-c3v}).
```
Proposed:
```tex
Folgt
auf eine Spiegelung an der Ebene durch ein Wasserstoffatom die Drehung $C_3$, so ergibt sich eine Spiegelung an
einer zweiten Ebene; folgt dagegen auf $C_3$ dieselbe Spiegelung, so ergibt sich eine Spiegelung an der
dritten (\ref{chl-ch21-pgr-c3v}).
```
Reason: two "gefolgt von" insertions between subject and verb; German states the order with a verb.

**F28** · Where: ch21_01.tex:194–195 · Severity: suggestion · Pattern: G
Now:
```tex
die $(x,y,z)$ in die Koordinaten nach der Bewegung überführt, und
die Multiplikation zweier solcher Matrizen liefert jeden Eintrag von Tabelle~\ref{tab-ch21-pgr-c2v}.
```
Proposed:
```tex
die $(x,y,z)$ in die Koordinaten nach der Bewegung überführt.
Multiplizieren wir zwei solche Matrizen, so erhalten wir jeden Eintrag von Tabelle~\ref{tab-ch21-pgr-c2v}.
```
Reason: a nominalized operation as subject, chained with ", und".

**F29** · Where: ch21_01.tex:200 · Severity: suggestion · Pattern: C
Now:
```tex
Punktgruppen tragen kurze Namen, die Schoenflies-Symbole, die ihre wichtigsten Elemente festhalten.
```
Proposed:
```tex
Punktgruppen tragen kurze Namen, die Schoenflies-Symbole. Diese halten die wichtigsten Elemente der Gruppe fest.
```
Reason: "die …, die ihre": apposition and relative clause in a row, and "ihre" can mean the names or the groups.

**F30** · Where: ch21_01.tex:202–203 · Severity: suggestion · Pattern: B
Now:
```tex
Der Index gibt $n$ an, gefolgt von der
Art der Spiegelebene, v, h oder d.
```
Proposed:
```tex
Der Index gibt $n$ an und danach die
Art der Spiegelebene (v, h oder d).
```
Reason: "gefolgt von" tail and a second apposition after it.

**F31** · Where: ch21_01.tex:203–204 · Severity: should-fix · Pattern: B
Now:
```tex
Die Buchstaben $T$, $O$ und $I$ bezeichnen die Gruppen von Formen
mit mehreren Achsen hoher Zähligkeit, des Tetraeders, des Oktaeders und des Ikosaeders, und $S$
```
Proposed:
```tex
Die Buchstaben $T$, $O$ und $I$ bezeichnen die Gruppen des Tetraeders,
des Oktaeders und des Ikosaeders, also von Formen mit mehreren Achsen hoher Zähligkeit, und $S$
```
Reason: the genitive apposition "des Tetraeders, …" first reads as depending on "Zähligkeit".

**F32** · Where: ch21_01.tex:212 · Severity: suggestion · Pattern: D
Now:
```tex
nimmt das Diagramm die Hauptachse $C_n$ und fragt,
```
Proposed:
```tex
geht das Diagramm von der Hauptachse $C_n$ aus und fragt,
```
Reason: "nimmt die Hauptachse" renders "takes the principal axis".

**F33** · Where: ch21_01.tex:216–217 · Severity: suggestion · Pattern: B
Now:
```tex
Es ist nicht linear, und seine einzige
Achse, die $C_2$-Achse, ist seine Hauptachse, ohne zweizählige Achse senkrecht dazu.
```
Proposed:
```tex
Es ist nicht linear, und seine einzige
Achse $C_2$ ist seine Hauptachse; senkrecht dazu steht keine zweizählige Achse.
```
Reason: apposition inside the subject and a verbless "ohne"-tail after the predicate.

**F34** · Where: ch21_01.tex:225–226 · Severity: should-fix · Pattern: B
Now:
```tex
Drehspiegelachsen $S_4$, also ist seine Gruppe $T_\mathrm{d}$, die Gruppe des regulären Tetraeders,
mit der Ordnung \val{s211-h-td}.
```
Proposed:
```tex
Drehspiegelachsen $S_4$. Seine Gruppe ist also $T_\mathrm{d}$, die Gruppe des regulären Tetraeders;
ihre Ordnung beträgt \val{s211-h-td}.
```
Reason: two trailing appositions after the conclusion; the order hangs on "Tetraeders".

**F35** · Where: ch21_01.tex:231–233 · Severity: should-fix · Pattern: B
Now:
```tex
Buckminsterfulleren, $\mathrm{C_{60}}$, ein hohler Käfig aus Kohlenstoffatomen, hat seine Atome an
den Ecken von \val{s211-c60-pent} Fünfecken und \val{s211-c60-hex} Sechsecken, nach dem Muster eines
Fußballs.
```
Proposed:
```tex
Buckminsterfulleren ($\mathrm{C_{60}}$) ist ein hohler Käfig aus Kohlenstoffatomen. Wie bei einem
Fußball sitzen seine Atome an den Ecken von \val{s211-c60-pent} Fünfecken und \val{s211-c60-hex}
Sechsecken.
```
Reason: two appositions before the verb and a trailing "nach dem Muster eines Fußballs".

**F36** · Where: ch21_01.tex:234 · Severity: suggestion · Pattern: A
Now:
```tex
Achse, und es gibt \val{s211-c60-c5-w} davon, also schickt das Diagramm
```
Proposed:
```tex
Achse. Es gibt \val{s211-c60-c5-w} davon, also schickt das Diagramm
```
Reason: ", und … also" chains definition, count and conclusion.

**F37** · Where: ch21_01.tex:236–237 · Severity: suggestion · Pattern: G
Now:
```tex
Drehungen, die zusammen mit den halben Drehungen und $E$ die Zahl \val{s211-ih-rot} ergeben, und die
Verknüpfung jeder Drehung mit der Inversion verdoppelt die Anzahl.
```
Proposed:
```tex
Drehungen, die zusammen mit den halben Drehungen und $E$ die Zahl \val{s211-ih-rot} ergeben.
Verknüpfen wir jede Drehung mit der Inversion, so verdoppelt sich die Anzahl.
```
Reason: a nominalized operation ("die Verknüpfung") as subject after ", und".

**F38** · Where: ch21_01.tex:240–241 · Severity: should-fix · Pattern: D
Now:
```tex
Lineare Moleküle fallen in zwei Gruppen unendlicher Ordnung, die mit $C_\infty$ für ihre Drehungen um
jeden beliebigen Winkel geschrieben werden.
```
Proposed:
```tex
Lineare Moleküle fallen in zwei Gruppen unendlicher Ordnung; die Symbole dieser Gruppen enthalten $C_\infty$
für die Drehungen um jeden beliebigen Winkel.
```
Reason: "die mit … geschrieben werden" renders "written with"; the reader first takes "die" for the molecules.

**F39** · Where: ch21_01.tex:246–247 · Severity: suggestion · Pattern: A
Now:
```tex
Hypochlorige Säure, HOCl, ist gewinkelt und hat nur ihre Molekülebene, ihre
Gruppe ist also $C_\mathrm{s}$.
```
Proposed:
```tex
Hypochlorige Säure (HOCl) ist gewinkelt und hat nur ihre Molekülebene; ihre
Gruppe ist also $C_\mathrm{s}$.
```
Reason: comma splice before the conclusion.

**F40** · Where: ch21_01.tex:247–248 · Severity: suggestion · Pattern: C
Now:
```tex
Bromchlorfluormethan, \mbox{CHBrClF}, mit vier verschiedenen Atomen
an seinem Kohlenstoffatom, hat kein Element außer der Identität und gehört zu $C_1$.
```
Proposed:
```tex
Bromchlorfluormethan (\mbox{CHBrClF}) trägt vier verschiedene Atome
an seinem Kohlenstoffatom, hat kein Element außer der Identität und gehört zu $C_1$.
```
Reason: formula and "mit"-phrase between subject and verb.

**F41** · Where: ch21_01.tex:266–268 · Severity: suggestion · Pattern: A
Now:
```tex
Kohlenstoffdioxid gehört zu
$D_{\infty\mathrm{h}}$, sein Inversionszentrum kehrt jeden Dipol um, und sein Dipolmoment ist aus
Symmetriegründen null.
```
Proposed:
```tex
Kohlenstoffdioxid gehört zu
$D_{\infty\mathrm{h}}$. Sein Inversionszentrum kehrt jeden Dipol um, und sein Dipolmoment ist aus
Symmetriegründen null.
```
Reason: three main clauses joined by commas.

**F42** · Where: ch21_01.tex:268–270 · Severity: should-fix · Pattern: B
Now:
```tex
Schwefeldioxid gehört zu $C_{2\mathrm{v}}$, einer Gruppe, die einen Dipol
entlang der $C_2$-Achse erlaubt, und sein gemessener Dipol von $\val{s211-mu-so2}\ \mathrm{D}$ zeigt
in diese Richtung.
```
Proposed:
```tex
Schwefeldioxid gehört zu $C_{2\mathrm{v}}$. Diese Gruppe erlaubt einen Dipol
entlang der $C_2$-Achse, und der gemessene Dipol von $\val{s211-mu-so2}\ \mathrm{D}$ zeigt
in diese Richtung.
```
Reason: ", einer Gruppe, die" (role file example), then ", und sein" whose referent is two nouns back.

**F43** · Where: ch21_01.tex:270–273 · Severity: should-fix · Pattern: A
Now:
```tex
Wasser, ebenfalls $C_{2\mathrm{v}}$, hat einen gemessenen Dipol von
$\val{s211-mu-h2o}\ \mathrm{D}$ entlang seiner $C_2$-Achse und Ammoniak, $C_{3\mathrm{v}}$, einen von
$\val{s211-mu-nh3}\ \mathrm{D}$ entlang seiner $C_3$-Achse, während die Dipole von Methan
($T_\mathrm{d}$) und Benzol ($D_{6\mathrm{h}}$) aus Symmetriegründen null sind.
```
Proposed:
```tex
Wasser (ebenfalls $C_{2\mathrm{v}}$) hat einen gemessenen Dipol von
$\val{s211-mu-h2o}\ \mathrm{D}$ entlang seiner $C_2$-Achse, Ammoniak ($C_{3\mathrm{v}}$) einen von
$\val{s211-mu-nh3}\ \mathrm{D}$ entlang seiner $C_3$-Achse. Die Dipole von Methan
($T_\mathrm{d}$) und Benzol ($D_{6\mathrm{h}}$) sind dagegen aus Symmetriegründen null.
```
Reason: 45 words with comma-set group symbols, an elliptical second clause and a "während" clause.

**F44** · Where: ch21_01.tex:275–276 · Severity: suggestion · Pattern: E
Now:
```tex
(Abschnitt~\ref{sec-ch19-polar}), und
die Gruppe kann nicht sagen, ob er groß oder klein ist.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch19-polar}). Ob
er groß oder klein ist, kann die Gruppe nicht sagen.
```
Reason: the known topic (size) belongs in front; the ", und" tail weakens the paragraph's last point.

**F45** · Where: ch21_01.tex:281–282 · Severity: suggestion · Pattern: A
Now:
```tex
Elektronegativität stark unterscheiden (Tabelle~\ref{tab-ch19-pol-chi}), und doch hat es kein
Dipolmoment, Ammoniak dagegen schon.
```
Proposed:
```tex
Elektronegativität stark unterscheiden (Tabelle~\ref{tab-ch19-pol-chi}). Dennoch hat es kein
Dipolmoment, Ammoniak dagegen schon.
```
Reason: the surprise of the box should not hang on ", und doch" after a reference.

**F46** · Where: ch21_01.tex:282–285 · Severity: should-fix · Pattern: A
Now:
```tex
Das ebene
$\mathrm{BF_3}$-Molekül gehört zu $D_{3\mathrm{h}}$, mit einer horizontalen Spiegelebene und
\val{s211-bf3-c2-w} zweizähligen Achsen, sodass keine Richtung in allen seinen Elementen liegt, und
seine drei Bindungsdipole heben sich exakt auf, wie groß sie auch sind.
```
Proposed:
```tex
Das ebene
$\mathrm{BF_3}$-Molekül gehört zu $D_{3\mathrm{h}}$. Bei einer horizontalen Spiegelebene und
\val{s211-bf3-c2-w} zweizähligen Achsen liegt keine Richtung in allen seinen Elementen, und
seine drei Bindungsdipole heben sich exakt auf, wie groß sie auch sind.
```
Reason: "mit"-tail, "sodass" and ", und" chain four statements in one sentence.

**F47** · Where: ch21_01.tex:306–307 · Severity: suggestion · Pattern: B
Now:
```tex
vertraute Fall, ein
Kohlenstoffatom mit vier verschiedenen Substituenten.
```
Proposed:
```tex
vertraute Fall eines
Kohlenstoffatoms mit vier verschiedenen Substituenten.
```
Reason: trailing nominative apposition after the predicate.

**F48** · Where: ch21_01.tex:307–308 · Severity: suggestion · Pattern: D
Now:
```tex
Seine beiden Enantiomere drehen die Ebene
polarisierten Lichts um gleiche Winkel
```
Proposed:
```tex
Seine beiden Enantiomere drehen die
Polarisationsebene des Lichts um gleiche Winkel
```
Reason: German names the "Polarisationsebene"; "die Ebene polarisierten Lichts" renders the English.

**F49** · Where: ch21_01.tex:315–316 · Severity: suggestion · Pattern: B
Now:
```tex
ist eben, mit seinen Chloratomen auf entgegengesetzten
Seiten der Doppelbindung.
```
Proposed:
```tex
ist eben; seine Chloratome stehen auf entgegengesetzten
Seiten der Doppelbindung.
```
Reason: the English "with its chlorine atoms on …" tail.

**F50** · Where: ch21_01.tex:338–339 · Severity: suggestion · Pattern: B
Now:
```tex
Das ebene Dichlorethen hat eine zweizählige Achse, senkrecht zur Molekülebene durch die Mitte der
C=C-Bindung, und keine zweizählige Achse senkrecht zu dieser.
```
Proposed:
```tex
Das ebene Dichlorethen hat eine zweizählige Achse, die senkrecht zur Molekülebene durch die Mitte der
C=C-Bindung verläuft; senkrecht zu dieser Achse steht keine weitere zweizählige Achse.
```
Reason: verbless apposition, and "senkrecht zu dieser" can point to the bond or to the axis.

**F51** · Where: ch21_01.tex:349–350 · Severity: suggestion · Pattern: A
Now:
```tex
entlang der Achse zeigen, und ohne Drehspiegelung ist das Molekül chiral; die Verdrillung kann in
beide Richtungen gehen, und die beiden Formen sind Spiegelbilder.
```
Proposed:
```tex
entlang der Achse zeigen, und ohne Drehspiegelung ist das Molekül chiral. Die Verdrillung kann in
beide Richtungen gehen; die beiden Formen sind Spiegelbilder.
```
Reason: four main clauses in one sentence.

**F52** · Where: ch21_01.tex:355–358 · Severity: suggestion · Pattern: E
Now:
```tex
Sie würde jedes Wasserstoffatom des einen Endes zum anderen Ende bringen,
es dabei aber in der Ebene seiner eigenen $\mathrm{CH_2}$-Gruppe lassen, während die
$\mathrm{CH_2}$-Gruppe an jenem Ende um eine Vierteldrehung verdreht ist und dort kein Wasserstoffatom
hat.
```
Proposed:
```tex
Sie würde jedes Wasserstoffatom des einen Endes zum anderen Ende bringen
und es dabei in der Ebene seiner eigenen $\mathrm{CH_2}$-Gruppe lassen. Die
$\mathrm{CH_2}$-Gruppe an jenem Ende ist aber um eine Vierteldrehung verdreht und hat in dieser Ebene kein Wasserstoffatom.
```
Reason: the decisive fact sits in a "während" clause, and "dort" has no clear place.

### ch21_01_practice.tex

**F53** · Where: ch21_01_practice.tex:19–21 · Severity: should-fix · Pattern: B
Now:
```tex
\practiceitem{prc-ch21-pgr-ozone}{Ozon, $\mathrm{O_3}$, ist gewinkelt, mit einem zentralen
Sauerstoffatom, das an zwei endständige gebunden ist, ganz ähnlich wie $\mathrm{SO_2}$; in der
Stratosphäre schirmt es den Erdboden vor ultraviolettem Sonnenlicht ab.
```
Proposed:
```tex
\practiceitem{prc-ch21-pgr-ozone}{Ozon ($\mathrm{O_3}$) ist ganz ähnlich wie $\mathrm{SO_2}$
gewinkelt: Ein zentrales Sauerstoffatom ist an zwei endständige gebunden. In der
Stratosphäre schirmt Ozon den Erdboden vor ultraviolettem Sonnenlicht ab.
```
Reason: "mit …, das …, ganz ähnlich wie SO2" trails after "gewinkelt", and "es" can mean the central atom.

### ch21_01_solutions.tex

**F54** · Where: ch21_01_solutions.tex:15–16 · Severity: suggestion · Pattern: A
Now:
```tex
also
greift die zweite Frage, und mit einer $C_4$-Achse, aber ohne $C_5$-Achse ist die Gruppe
```
Proposed:
```tex
also
greift die zweite Frage. Mit einer $C_4$-Achse, aber ohne $C_5$-Achse ist die Gruppe
```
Reason: the answer to the next chart question starts a new step.

**F55** · Where: ch21_01_solutions.tex:22–23 · Severity: suggestion · Pattern: B
Now:
```tex
Nur $C_{\infty\mathrm{v}}$ lässt eine Richtung frei, die
Molekülachse, also kann allein OCS polar sein;
```
Proposed:
```tex
Nur $C_{\infty\mathrm{v}}$ lässt eine Richtung frei, nämlich die
Molekülachse, also kann allein OCS polar sein;
```
Reason: the bare apposition after the verb reads like a list item.

**F56** · Where: ch21_01_solutions.tex:35–36 · Severity: suggestion · Pattern: E
Now:
```tex
die Gruppe ist $D_{3\mathrm{h}}$, mit
außerdem \val{s211-p2-sv-w} vertikalen Ebenen.
```
Proposed:
```tex
die Gruppe ist $D_{3\mathrm{h}}$; dazu kommen
\val{s211-p2-sv-w} vertikale Ebenen.
```
Reason: "mit außerdem … Ebenen" is not German word order.

**F57** · Where: ch21_01_solutions.tex:37–39 · Severity: suggestion · Pattern: C
Now:
```tex
Stattdessen halbieren
\val{s211-p2-sd-w} vertikale Ebenen, von denen jede die C--C-Bindung und je ein Wasserstoffatom
beider Enden enthält, die Winkel zwischen den zweizähligen Achsen;
```
Proposed:
```tex
Stattdessen enthalten
\val{s211-p2-sd-w} vertikale Ebenen jeweils die C--C-Bindung und je ein Wasserstoffatom
beider Enden und halbieren die Winkel zwischen den zweizähligen Achsen;
```
Reason: a 15-word relative clause separates subject and object of "halbieren".

**F58** · Where: ch21_01_solutions.tex:48–49 · Severity: should-fix · Pattern: C
Now:
```tex
Seine Gruppe ist demnach $C_{2\mathrm{v}}$, die die
$C_2$-Achse frei lässt, also ist ein Dipol entlang dieser Achse erlaubt.
```
Proposed:
```tex
Seine Gruppe ist demnach $C_{2\mathrm{v}}$. Diese Gruppe lässt die
$C_2$-Achse frei, also ist ein Dipol entlang dieser Achse erlaubt.
```
Reason: "die die" (OS, P3) after a bare symbol, which has no gender for the relative pronoun to agree with.

**F59** · Where: ch21_01_solutions.tex:53–54 · Severity: suggestion · Pattern: C
Now:
```tex
Kohlenstoffdioxid gehört zu $D_{\infty\mathrm{h}}$, deren Inversionszentrum jeden Vektor umkehrt,
also ist sein Dipolmoment aus Symmetriegründen null.
```
Proposed:
```tex
Kohlenstoffdioxid gehört zu $D_{\infty\mathrm{h}}$. Das Inversionszentrum dieser Gruppe kehrt jeden Vektor um,
also ist das Dipolmoment des Kohlenstoffdioxids aus Symmetriegründen null.
```
Reason: "deren" needs a feminine noun but finds only the symbol.

**F60** · Where: ch21_01_solutions.tex:82–84 · Severity: should-fix · Pattern: E
Now:
```tex
Auch das 1,3-Isomer hat seine zweizählige Achse in der Ringebene, durch das
Kohlenstoffatom zwischen den beiden chlortragenden und das gegenüberliegende Kohlenstoffatom, und
dieselben zwei Arten von Ebenen, also gehört es ebenfalls zu $C_{2\mathrm{v}}$.
```
Proposed:
```tex
Auch das 1,3-Isomer hat seine zweizählige Achse in der Ringebene, und zwar durch das
Kohlenstoffatom zwischen den beiden chlortragenden und das gegenüberliegende Kohlenstoffatom. Es hat
dieselben zwei Arten von Ebenen und gehört daher ebenfalls zu $C_{2\mathrm{v}}$.
```
Reason: after the long "durch"-phrase, "und dieselben zwei Arten von Ebenen" no longer finds "hat".

**F61** · Where: ch21_01_solutions.tex:87–89 · Severity: should-fix · Pattern: A
Now:
```tex
senkrecht auf ihr, und die Ringebene ist eine $\sigma_\mathrm{h}$, also ist seine Gruppe
$D_{2\mathrm{h}}$, mit der Ordnung \val{s211-p6-h-para-w}, und sie enthält die Inversion am
Mittelpunkt des Rings.
```
Proposed:
```tex
senkrecht auf ihr, und die Ringebene ist eine $\sigma_\mathrm{h}$. Seine Gruppe ist also
$D_{2\mathrm{h}}$, mit der Ordnung \val{s211-p6-h-para-w}; diese Gruppe enthält die Inversion am
Mittelpunkt des Rings.
```
Reason: five clauses in one sentence, ending on "sie", which first reads as "die Ordnung".

**F62** · Where: ch21_01_solutions.tex:98–99 · Severity: should-fix · Pattern: B
Now:
```tex
so lässt die Folge ein Atom an seinem Platz, das auf \val{s211-c3v-c3sa-fix}, und vertauscht
die beiden anderen.
```
Proposed:
```tex
so lässt die Folge ein Atom an seinem Platz, nämlich das auf \val{s211-c3v-c3sa-fix}, und vertauscht
die beiden anderen.
```
Reason: ", das auf H" reads as the start of a relative clause that never gets its verb.

**F63** · Where: ch21_01_solutions.tex:106–107 · Severity: suggestion · Pattern: D
Now:
```tex
(c) Die Drehungen verknüpfen
sich als Umdrehungen:
```
Proposed:
```tex
(c) Die Drehungen setzen
sich wie Bruchteile einer Umdrehung zusammen:
```
Reason: "verknüpfen sich als Umdrehungen" renders "combine as turns" and says nothing to a German reader.

**F64** · Where: ch21_01_solutions.tex:122–124 · Severity: suggestion · Pattern: E
Now:
```tex
Eine
zweizählige Achse verläuft durch das Cobaltatom und die Mitte jedes Rings, senkrecht zu $C_3$, und
eine halbe Drehung um sie
```
Proposed:
```tex
Durch
das Cobaltatom und die Mitte jedes Rings verläuft eine zweizählige Achse senkrecht zu $C_3$, und
eine halbe Drehung um sie
```
Reason: "eine Achse … durch die Mitte jedes Rings" first reads as one axis through all rings; the known place
belongs in front.

**F65** · Where: ch21_01_solutions.tex:132–133 · Severity: suggestion · Pattern: C
Now:
```tex
Spiegelbilder, die keine Drehung zur
Deckung bringt;
```
Proposed:
```tex
Spiegelbilder, die sich durch keine Drehung zur
Deckung bringen lassen;
```
Reason: "die" is the object of "bringt"; the reader first takes it as the subject.

### ch21_02.tex

**F66** · Where: ch21_02.tex:8–9 · Severity: should-fix · Pattern: C
Now:
```tex
die Charaktere, ordnen alles, was ein Molekül hat, wenigen Symmetrietypen zu, die
die Charaktertafel aufführt.}
```
Proposed:
```tex
die Charaktere, ordnen alles, was ein Molekül hat, wenigen Symmetrietypen zu;
die Charaktertafel führt diese Symmetrietypen auf.}
```
Reason: "die die" at the end of the key idea, after an apposition and a "was" clause.

**F67** · Where: ch21_02.tex:14–15 · Severity: suggestion · Pattern: B
Now:
```tex
\val{s212-c2v-h-word} Operationen verhält, mit $\val{s212-c2v-a1-e}$, wo es unverändert bleibt, und
$\val{s212-c2v-b1-c2}$, wo sein Vorzeichen umgekehrt wird.
```
Proposed:
```tex
\val{s212-c2v-h-word} Operationen verhält: $\val{s212-c2v-a1-e}$ steht, wo es unverändert bleibt, und
$\val{s212-c2v-b1-c2}$, wo sein Vorzeichen umgekehrt wird.
```
Reason: the "mit"-tail after the verb is English ("with 1 where …").

**F68** · Where: ch21_02.tex:19–20 · Severity: suggestion · Pattern: E
Now:
```tex
Die halbe
Drehung $C_2$ kehrt sein Vorzeichen um, und ebenso die Spiegelung an der Molekülebene.
```
Proposed:
```tex
Die halbe
Drehung $C_2$ und die Spiegelung an der Molekülebene kehren sein Vorzeichen um.
```
Reason: the second subject trails after the verb (English "and so does").

**F69** · Where: ch21_02.tex:27–28 · Severity: should-fix · Pattern: B
Now:
```tex
Diese Zahlen, die Charaktere, ordnen jede Funktion einer von wenigen Arten zu, den
Symmetrietypen, oder einer Summe von ihnen.
```
Proposed:
```tex
Diese Zahlen, die Charaktere, ordnen jede Funktion einem von wenigen
Symmetrietypen oder einer Summe von ihnen zu.
```
Reason: after the particle "zu" come an apposition and a second dative object; the reader has to rebuild the
sentence.

**F70** · Where: ch21_02.tex:41–43 · Severity: should-fix · Pattern: C
Now:
```tex
dieses Buch folgt
der Wahl, die die Bezeichnungen aus Abschnitt~\ref{sec-ch20-hybrids} und die des Programms Psi4
(Abschnitt~\ref{sec-ch20-hartreefock}) liefert.
```
Proposed:
```tex
dieses Buch folgt
der Wahl, aus der sich die Bezeichnungen aus Abschnitt~\ref{sec-ch20-hybrids} und die des Programms Psi4
(Abschnitt~\ref{sec-ch20-hartreefock}) ergeben.
```
Reason: "die die", and the verb "liefert" comes 15 words later.

**F71** · Where: ch21_02.tex:78–79 · Severity: suggestion · Pattern: B
Now:
```tex
Die Funktionen, auf die sie wirkt, hier
$\mathrm{p}_x$, $\mathrm{p}_y$ und $\mathrm{p}_z$, bilden die \term{Basis}.
```
Proposed:
```tex
Die Funktionen, auf die sie wirkt (hier
$\mathrm{p}_x$, $\mathrm{p}_y$ und $\mathrm{p}_z$), bilden die \term{Basis}.
```
Reason: the "hier"-apposition between relative clause and verb reads as part of the clause.

**F72** · Where: ch21_02.tex:107–108 · Severity: should-fix · Pattern: C
Now:
```tex
Ein Satz von Matrizen, eine für jede Operation einer Gruppe, die sich genau so multiplizieren wie die
Operationen, ist eine \term{Darstellung} der Gruppe.
```
Proposed:
```tex
Ein Satz von Matrizen, eine für jede Operation einer Gruppe, ist eine \term{Darstellung} der Gruppe,
wenn sich die Matrizen genau so multiplizieren wie die Operationen.
```
Reason: the relative "die" follows "Gruppe" and must be traced past two nouns to "Matrizen" (a key definition).

**F73** · Where: ch21_02.tex:153 · Severity: suggestion · Pattern: B
Now:
```tex
Spiegelungen dieselbe Operation, gesehen von Achsen aus, die um $C_3$ gedreht sind.
```
Proposed:
```tex
Spiegelungen dieselbe Operation, betrachtet in einem um $C_3$ gedrehten Achsensystem.
```
Reason: "gesehen von Achsen aus, die" is a trailing English participle phrase with a relative clause.

**F74** · Where: ch21_02.tex:161–162 · Severity: suggestion · Pattern: C
Now:
```tex
Die Drehung $C_3$ ist auch die erste Operation, der wir begegnen, die eine Funktion in eine
Kombination von zweien überführt.
```
Proposed:
```tex
Mit der Drehung $C_3$ begegnet uns auch zum ersten Mal eine Operation, unter der eine Funktion in eine
Kombination von zweien übergeht.
```
Reason: two relative clauses in a row ("der …, die"), and "die eine Funktion" allows "die" as object.

**F75** · Where: ch21_02.tex:164–167 · Severity: suggestion · Pattern: D
Now:
```tex
denn der Punkt $(1,\ 0)$ geht
nach $(\cos\theta,\ \sin\theta)$ und der Punkt $(0,\ 1)$ nach $(-\sin\theta,\ \cos\theta)$. Da
$(x,\ y)$ gleich $x(1,\ 0)+y(0,\ 1)$ ist, geht dieser Punkt nach $x$ mal dem ersten Bildpunkt plus
$y$ mal dem zweiten.
```
Proposed:
```tex
denn der Punkt $(1,\ 0)$ geht
in $(\cos\theta,\ \sin\theta)$ über und der Punkt $(0,\ 1)$ in $(-\sin\theta,\ \cos\theta)$. Da
$(x,\ y)$ gleich $x(1,\ 0)+y(0,\ 1)$ ist, geht dieser Punkt in $x$ mal den ersten Bildpunkt plus
$y$ mal den zweiten über.
```
Reason: "geht nach" renders "goes to"; German mathematics says "geht in … über".

**F76** · Where: ch21_02.tex:189 · Severity: suggestion · Pattern: B
Now:
```tex
$\val{s212-c2v-b1-syz}$, die erste Zeile von Abbildung~\ref{fig-ch21-chr-porbitals}.
```
Proposed:
```tex
$\val{s212-c2v-b1-syz}$; das ist die erste Zeile von Abbildung~\ref{fig-ch21-chr-porbitals}.
```
Reason: trailing apposition after a list of four values.

**F77** · Where: ch21_02.tex:234–235 · Severity: should-fix · Pattern: C
Now:
```tex
  \caption{Die Symmetrie des Ammoniaks hat zwei eindimensionale Symmetrietypen und einen
  zweidimensionalen, E, der Paare wie $(x,\ y)$ enthält, die von den Drehungen des Moleküls gemischt werden.
```
Proposed:
```tex
  \caption{Die Symmetrie des Ammoniaks hat zwei eindimensionale Symmetrietypen und einen
  zweidimensionalen (E); dieser enthält Paare wie $(x,\ y)$, die von den Drehungen des Moleküls gemischt werden.
```
Reason: apposition plus two nested relative clauses ("E, der …, die …") in the caption's message sentence.

**F78** · Where: ch21_02.tex:266–267 · Severity: suggestion · Pattern: B
Now:
```tex
heißt A, wenn er unter der Hauptdrehung, der Drehung $C_n$ mit dem größten $n$,
symmetrisch ist, und B, wenn er dort antisymmetrisch ist, mit dem Charakter $\val{s212-c2v-b1-c2}$.
```
Proposed:
```tex
heißt A, wenn er unter der Hauptdrehung (der Drehung $C_n$ mit dem größten $n$)
symmetrisch ist, und B, wenn er dort antisymmetrisch ist, also den Charakter $\val{s212-c2v-b1-c2}$ hat.
```
Reason: an apposition inside the "wenn" clause and a "mit"-tail after it.

**F79** · Where: ch21_02.tex:269–272 · Severity: should-fix · Pattern: B
Now:
```tex
Der Index 1 oder 2 kennzeichnet einen Symmetrietyp als symmetrisch
oder antisymmetrisch unter einer zweizähligen Achse senkrecht zur Hauptachse oder, in Gruppen ohne
eine solche Achse wie $C_{2\mathrm{v}}$ und $C_{3\mathrm{v}}$, unter einer vertikalen Spiegelebene,
in $C_{2\mathrm{v}}$ unter $\sigma_\mathrm{v}(xz)$.
```
Proposed:
```tex
Der Index 1 oder 2 kennzeichnet einen Symmetrietyp als symmetrisch
oder antisymmetrisch unter einer zweizähligen Achse senkrecht zur Hauptachse. In Gruppen ohne
eine solche Achse, wie $C_{2\mathrm{v}}$ und $C_{3\mathrm{v}}$, gilt das für eine vertikale Spiegelebene,
in $C_{2\mathrm{v}}$ für $\sigma_\mathrm{v}(xz)$.
```
Reason: three "unter"-phrases and an inserted condition after one verb; "Achse wie C2v" also reads as if the axis
were like C2v.

**F80** · Where: ch21_02.tex:297 · Severity: suggestion · Pattern: B
Now:
```tex
einen Symmetrietyp der Dimension zwei, und sein Charakter unter $C_3$, $\val{s212-c3v-e-c3}$, ist die
```
Proposed:
```tex
einen Symmetrietyp der Dimension zwei, und sein Charakter $\val{s212-c3v-e-c3}$ unter $C_3$ ist die
```
Reason: §3c: the value names "sein Charakter" and belongs at the noun, without commas.

**F81** · Where: ch21_02.tex:305–306 · Severity: suggestion · Pattern: D
Now:
```tex
sind daher entartet im Sinne von Abschnitt~\ref{sec-ch15-tunneling}, und hier verlangt das allein die
Symmetrie.
```
Proposed:
```tex
sind daher entartet (Abschnitt~\ref{sec-ch15-tunneling}), und zwar hier allein aus
Symmetriegründen.
```
Reason: "im Sinne von Abschnitt" calque, and "verlangt das allein die Symmetrie" leaves subject and object open.

**F82** · Where: ch21_02.tex:309–310 · Severity: suggestion · Pattern: B
Now:
```tex
\opchemterm{totalsymmetrische Symmetrietyp}\index{totalsymmetrischer Symmetrietyp}, in beiden Tafeln
$\mathrm{A}_1$.
```
Proposed:
```tex
\opchemterm{totalsymmetrische Symmetrietyp}\index{totalsymmetrischer Symmetrietyp}; in beiden Tafeln
heißt er $\mathrm{A}_1$.
```
Reason: the trailing verbless apposition after the defined term.

**F83** · Where: ch21_02.tex:325–326 · Severity: suggestion · Pattern: D
Now:
```tex
Die Summe ist null, die Zeilen sind also orthogonal im Sinne von
Abschnitt~\ref{sec-ch14-operators}.
```
Proposed:
```tex
Die Summe ist null, die Zeilen sind also orthogonal
(Abschnitt~\ref{sec-ch14-operators}).
```
Reason: "im Sinne von Abschnitt" calque, as in F3 and F81.

**F84** · Where: ch21_02.tex:326–328 · Severity: suggestion · Pattern: B
Now:
```tex
Dieselbe Summe für eine Zeile mit sich selbst ergibt die Ordnung
der Gruppe, $h$, die für $C_{2\mathrm{v}}$ gleich $\val{s212-c2v-h}$
und für $C_{3\mathrm{v}}$ gleich $\val{s212-c3v-h}$ ist.
```
Proposed:
```tex
Dieselbe Summe für eine Zeile mit sich selbst ergibt die Ordnung $h$
der Gruppe. Für $C_{2\mathrm{v}}$ ist $h=\val{s212-c2v-h}$,
für $C_{3\mathrm{v}}$ ist $h=\val{s212-c3v-h}$.
```
Reason: §3c: the symbol belongs at its noun; the relative "die" after it then points to "Gruppe" or "Ordnung".

**F85** · Where: ch21_02.tex:346–347 · Severity: suggestion · Pattern: C
Now:
```tex
Die Häufigkeit, mit der der Symmetrietyp $\Gamma_i$
vorkommt, beträgt
```
Proposed:
```tex
Die Häufigkeit, mit der ein Symmetrietyp $\Gamma_i$
vorkommt, beträgt
```
Reason: "mit der der" stumbles like "die die" (OS, P3).

**F86** · Where: ch21_02.tex:392 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Basis, die die Operationen nie mischen, wie diese, lässt sich durch bloßes Hinsehen zerlegen,
```
Proposed:
```tex
Eine Basis wie diese, in der keine Operation Funktionen mischt, lässt sich durch bloßes Hinsehen zerlegen,
```
Reason: in "die die Operationen nie mischen" the first "die" is the object; the reader first takes it as subject.

**F87** · Where: ch21_02.tex:439–440 · Severity: should-fix · Pattern: C
Now:
```tex
Bestimmen Sie die Charaktere der drei 2p-Orbitale des Stickstoffs im Ammoniak, mit
dem Kurzbeispiel für $C_3$ und der Ebene, die die $x$-Achse enthält, für $\sigma_\mathrm{v}$.
```
Proposed:
```tex
Bestimmen Sie die Charaktere der drei 2p-Orbitale des Stickstoffs im Ammoniak. Nehmen Sie
für $C_3$ das Kurzbeispiel und für $\sigma_\mathrm{v}$ die Ebene durch die $x$-Achse.
```
Reason: "die Ebene, die die x-Achse enthält" can be read as the plane that the axis contains; "mit … für …" trails.

### ch21_02_practice.tex

**F88** · Where: ch21_02_practice.tex:10–11 · Severity: suggestion · Pattern: C
Now:
```tex
\practiceitem{prc-ch21-chr-pair}{Die Funktionen $xz$ und $yz$, die die Gestalt zweier d-Orbitale
angeben, gehören in der Gruppe des Wassers zu verschiedenen Symmetrietypen
```
Proposed:
```tex
\practiceitem{prc-ch21-chr-pair}{Die Funktionen $xz$ und $yz$ geben die Gestalt zweier d-Orbitale
an. Diese Funktionen gehören in der Gruppe des Wassers zu verschiedenen Symmetrietypen
```
Reason: "die die" at the start of the item; the relative clause holds a separate statement.

**F89** · Where: ch21_02_practice.tex:18–19 · Severity: should-fix · Pattern: C
Now:
```tex
die Spiegelung $\sigma_\mathrm{v}$ an der
Ebene, die die $x$-Achse enthält, die unten angegebenen Matrizen.
```
Proposed:
```tex
die Spiegelung $\sigma_\mathrm{v}$ an der
Ebene durch die $x$-Achse die unten angegebenen Matrizen.
```
Reason: three "die" in a row before the object of "haben", and the relative pronoun can be read as object.

**F90** · Where: ch21_02_practice.tex:35–36 · Severity: suggestion · Pattern: E
Now:
```tex
\practiceitem{prc-ch21-chr-rotation}{Zeichnen Sie Wasser mit einem gebogenen Pfeil um die $x$-Achse,
die senkrecht auf der Molekülebene steht, für eine Drehung um $x$.
```
Proposed:
```tex
\practiceitem{prc-ch21-chr-rotation}{Stellen Sie eine Drehung um $x$ dar, indem Sie Wasser mit einem
gebogenen Pfeil um die $x$-Achse zeichnen, die senkrecht auf der Molekülebene steht.
```
Reason: the purpose "für eine Drehung um x" trails after a relative clause.

**F91** · Where: ch21_02_practice.tex:56–59 · Severity: should-fix · Pattern: C
Now:
```tex
$\cos2\varphi$, $-\cos2\varphi$ und 1 auf ihrer Diagonalen, $\sin2\varphi$ an den beiden Stellen, die
$x$ und $y$ verknüpfen, und sonst Nullen. Schreiben Sie die drei Matrizen auf, für die Ebene, die die
$x$-Achse enthält, und für die Ebenen bei $\varphi=\SI{\val{s212-qe-ang}}{\degree}$ und
\SI{\val{s212-sv2-ang}}{\degree}, und bestimmen Sie ihre Spuren.
```
Proposed:
```tex
$\cos2\varphi$, $-\cos2\varphi$ und 1 auf ihrer Diagonalen, $\sin2\varphi$ an den beiden Stellen, die
$x$ mit $y$ verknüpfen, und sonst Nullen. Schreiben Sie die drei Matrizen für die Ebene durch die
$x$-Achse und für die Ebenen bei $\varphi=\SI{\val{s212-qe-ang}}{\degree}$ und
\SI{\val{s212-sv2-ang}}{\degree} auf, und bestimmen Sie ihre Spuren.
```
Reason: in "Stellen, die x und y verknüpfen" and "Ebene, die die x-Achse enthält" the pronoun can be subject or
object; the "für"-phrases trail after "auf".

### ch21_02_solutions.tex

**F92** · Where: ch21_02_solutions.tex:7–11 · Severity: should-fix · Pattern: B
Now:
```tex
Die halbe Drehung vertauscht die beiden Chloratome,
$\chi(C_2)=\val{s212-dcm-c2}$, und ebenso die Ebene $\sigma_\mathrm{v}(xz)$, die die
Wasserstoffatome enthält und zwischen den Chloratomen hindurchgeht,
$\chi(\sigma_\mathrm{v}(xz))=\val{s212-dcm-sxz}$.
Die Ebene $\sigma_\mathrm{v}'(yz)$ enthält beide Bindungen, $\chi(\sigma_\mathrm{v}'(yz))=\val{s212-dcm-syz}$.
```
Proposed:
```tex
Die halbe Drehung vertauscht die beiden Chloratome
($\chi(C_2)=\val{s212-dcm-c2}$), ebenso die Ebene $\sigma_\mathrm{v}(xz)$, in der die
Wasserstoffatome liegen und die zwischen den Chloratomen hindurchgeht
($\chi(\sigma_\mathrm{v}(xz))=\val{s212-dcm-sxz}$).
Die Ebene $\sigma_\mathrm{v}'(yz)$ enthält beide Bindungen ($\chi(\sigma_\mathrm{v}'(yz))=\val{s212-dcm-syz}$).
```
Reason: results set off by commas read as further objects, and "die die Wasserstoffatome enthält" stumbles.

**F93** · Where: ch21_02_solutions.tex:22–24 · Severity: suggestion · Pattern: E
Now:
```tex
dass $C_3$ die
Koordinate $x$ in $\val{s212-qe-cos}\,x+\val{s212-qe-sin}\,y$ überführt, so wie die Drehung
$\mathrm{p}_x$ dreht, und $z$ unverändert lässt.
```
Proposed:
```tex
dass $C_3$ die
Koordinate $x$ in $\val{s212-qe-cos}\,x+\val{s212-qe-sin}\,y$ überführt (so wie die Drehung
$\mathrm{p}_x$ dreht) und $z$ unverändert lässt.
```
Reason: after the "so wie" clause, "und z unverändert lässt" first attaches to the wrong clause.

**F94** · Where: ch21_02_solutions.tex:82–83 · Severity: suggestion · Pattern: F
Now:
```tex
also wird eine Drehung von $y$ nach $z$ zu einer Drehung
von $-y$ nach $z$, also zu einer im umgekehrten Sinn
```
Proposed:
```tex
also wird eine Drehung von $y$ nach $z$ zu einer Drehung
von $-y$ nach $z$, das heißt zu einer im umgekehrten Sinn
```
Reason: "also … also" in one sentence.

**F95** · Where: ch21_02_solutions.tex:140 · Severity: should-fix · Pattern: C
Now:
```tex
(a) Die Ebene, die die $x$-Achse enthält, liefert die Diagonalmatrix
```
Proposed:
```tex
(a) Die Ebene durch die $x$-Achse liefert die Diagonalmatrix
```
Reason: the relative pronoun can be read as object ("the plane that the x axis contains"), as in F87, F89, F91.

**F96** · Where: ch21_02_solutions.tex:143–144 · Severity: suggestion · Pattern: C
Now:
```tex
an
den beiden Stellen, die $x$ und $y$ verknüpfen;
```
Proposed:
```tex
an
den beiden Stellen, die $x$ mit $y$ verknüpfen;
```
Reason: with "x und y" the pronoun can be subject or object; "x mit y" leaves only the subject reading.

**F97** · Where: ch21_02_solutions.tex:161–162 · Severity: suggestion · Pattern: B
Now:
```tex
also bilden beide eine Klasse, mit dem Charakter $\val{s212-six-c3sq-tr}$ auf
$(x,\ y,\ z)$, demselben wie $\chi(C_3)$.
```
Proposed:
```tex
also bilden beide eine Klasse. Ihr Charakter auf $(x,\ y,\ z)$ ist $\val{s212-six-c3sq-tr}$,
derselbe wie $\chi(C_3)$.
```
Reason: a "mit"-tail and a dative apposition after the conclusion.

**F98** · Where: ch21_02_solutions.tex:172–173 · Severity: suggestion · Pattern: B
Now:
```tex
also ist jede Zeile durch eine Zahl pro Klasse festgelegt, eine
Liste mit so vielen Einträgen, wie es Klassen gibt.
```
Proposed:
```tex
also ist jede Zeile durch eine Zahl pro Klasse festgelegt, das heißt durch eine
Liste mit so vielen Einträgen, wie es Klassen gibt.
```
Reason: the nominative apposition after the participle has no noun to attach to.

### ch21_03.tex

**F99** · Where: ch21_03.tex:12–14 · Severity: should-fix · Pattern: C
Now:
```tex
Sie
erscheint stattdessen in einem Raman-Spektrum, das Licht erfasst, das von den Molekülen gestreut wird
und dessen Frequenz um die einer Schwingung erniedrigt ist.
```
Proposed:
```tex
Sie
erscheint stattdessen in einem Raman-Spektrum. Ein solches Spektrum erfasst Licht, das von den Molekülen gestreut wird
und dessen Frequenz um die einer Schwingung erniedrigt ist.
```
Reason: three nested relatives ("das …, das …, dessen"); in "das Licht erfasst" the first "das" can also be the
object.

**F100** · Where: ch21_03.tex:32–33 · Severity: suggestion · Pattern: D
Now:
```tex
unverändert, und eine ungerade Funktion ist eine, die unter dieser Spiegelung ihr Vorzeichen
wechselt.
```
Proposed:
```tex
unverändert, und ungerade heißt eine Funktion, die unter dieser Spiegelung ihr Vorzeichen
wechselt.
```
Reason: "ist eine, die" renders "is one that".

**F101** · Where: ch21_03.tex:37–38 · Severity: suggestion · Pattern: E
Now:
```tex
denselben Wert, ob wir eine Funktion integrieren oder die
durch die Operation bewegte Funktion.
```
Proposed:
```tex
denselben Wert, ob wir eine Funktion oder ihr Bild unter der
Operation integrieren.
```
Reason: the second object trails after the verb, with a participle chain ("die durch die Operation bewegte").

**F102** · Where: ch21_03.tex:75–76 · Severity: suggestion · Pattern: A
Now:
```tex
hat das Produkt der beiden Spuren als Spur, und
Gl.~\ref{eq-ch21-chr-reduce} zerlegt die Darstellung.
```
Proposed:
```tex
hat das Produkt der beiden Spuren als Spur.
Gl.~\ref{eq-ch21-chr-reduce} zerlegt dann die Darstellung.
```
Reason: the instruction to reduce is chained to the explanation of the trace.

**F103** · Where: ch21_03.tex:117–119 · Severity: suggestion · Pattern: B
Now:
```tex
also hat die
Summe die Charaktere $(\val{s213-salc-plus})$ von $\mathrm{a}_1$ und die Differenz die von
$\mathrm{b}_2$, $(\val{s213-salc-minus})$.
```
Proposed:
```tex
also hat die
Summe die Charaktere $(\val{s213-salc-plus})$ von $\mathrm{a}_1$ und die Differenz die Charaktere
$(\val{s213-salc-minus})$ von $\mathrm{b}_2$.
```
Reason: §3c: the characters trail after "b2"; the parallel form puts them at the noun, as in the first half.

**F104** · Where: ch21_03.tex:171 · Severity: suggestion · Pattern: B
Now:
```tex
Gleichtakt mit einer einzigen Frequenz bewegen, jede Normalschwingung unabhängig von den anderen.
```
Proposed:
```tex
Gleichtakt mit einer einzigen Frequenz bewegen; jede Normalschwingung ist von den anderen unabhängig.
```
Reason: verbless absolute phrase after the definition (English "each mode independent of the others").

**F105** · Where: ch21_03.tex:197–198 · Severity: should-fix · Pattern: C
Now:
```tex
Koordinaten enthalten die drei Translationen, die die Symmetrietypen von $x$,
$y$ und $z$ haben, und die drei Rotationen, die die von $R_x$, $R_y$ und $R_z$ haben.
```
Proposed:
```tex
Koordinaten enthalten die drei Translationen mit den Symmetrietypen von $x$,
$y$ und $z$ und die drei Rotationen mit denen von $R_x$, $R_y$ und $R_z$.
```
Reason: twice "die die … haben" with two plural nouns: either can be the subject (OS's pronoun rule).

**F106** · Where: ch21_03.tex:206–208 · Severity: suggestion · Pattern: B
Now:
```tex
Wasser hat demnach \val{s213-w-na1vib-w} Schwingungen vom Symmetrietyp $\mathrm{A}_1$, die
symmetrische Valenzschwingung und die Deformationsschwingung, die in jedem Augenblick die volle
Symmetrie des Moleküls bewahren.
```
Proposed:
```tex
Wasser hat demnach \val{s213-w-na1vib-w} Schwingungen vom Symmetrietyp $\mathrm{A}_1$, die
symmetrische Valenzschwingung und die Deformationsschwingung. Beide bewahren in jedem Augenblick die volle
Symmetrie des Moleküls.
```
Reason: the relative clause after the apposition seems to describe only the bend.

**F107** · Where: ch21_03.tex:211 · Severity: suggestion · Pattern: B
Now:
```tex
wie die der Wasserstofforbitale in Abbildung~\ref{fig-ch21-sel-salc} aufgebaut, aus der Summe und der
```
Proposed:
```tex
wie die der Wasserstofforbitale in Abbildung~\ref{fig-ch21-sel-salc} aufgebaut: aus der Summe und der
```
Reason: the "aus"-phrase after the participle is the answer to "wie aufgebaut"; the colon says so.

**F108** · Where: ch21_03.tex:221–222 · Severity: suggestion · Pattern: C
Now:
```tex
die Funktion in Klammern ist diejenige,
  die die Schwingung aktiv macht;
```
Proposed:
```tex
die Funktion in Klammern macht
  die Schwingung aktiv;
```
Reason: "diejenige, die die Schwingung" ("die die", and the pronoun can be read as object).

**F109** · Where: ch21_03.tex:244–246 · Severity: suggestion · Pattern: B
Now:
```tex
Der Grund, ein
schwingender Dipol, ist Gegenstand von
Abschnitt~\ref{sec-ch22-light}.
```
Proposed:
```tex
Der Grund ist ein
schwingender Dipol; ihn behandelt
Abschnitt~\ref{sec-ch22-light}.
```
Reason: the apposition holds the information; "ist Gegenstand von" is stiff.

**F110** · Where: ch21_03.tex:249–251 · Severity: should-fix · Pattern: C
Now:
```tex
und $x$, $y$ und $z$
stehen für die Komponenten des Dipolmoments des Moleküls, die die Symmetrietypen der Koordinaten
haben.
```
Proposed:
```tex
und $x$, $y$ und $z$
stehen für die Komponenten des Dipolmoments des Moleküls; diese haben die Symmetrietypen der Koordinaten.
```
Reason: "die die … haben" with two plural nouns: the pronoun can be subject or object.

**F111** · Where: ch21_03.tex:255 · Severity: suggestion · Pattern: A
Now:
```tex
und dem von $x$, $y$ oder $z$, und nach Gl.~\ref{eq-ch21-sel-rule} kann eines der
```
Proposed:
```tex
und dem von $x$, $y$ oder $z$. Nach Gl.~\ref{eq-ch21-sel-rule} kann eines der
```
Reason: the selection rule is the conclusion, not a continuation of the product.

**F112** · Where: ch21_03.tex:271–273 · Severity: suggestion · Pattern: B
Now:
```tex
ist ein ebenes Molekül der Punktgruppe
$C_{2\mathrm{v}}$, mit seiner C=O-Bindung entlang der $C_2$-Achse $z$ und seinen Atomen in der
$yz$-Ebene.
```
Proposed:
```tex
ist ein ebenes Molekül der Punktgruppe
$C_{2\mathrm{v}}$. Seine C=O-Bindung liegt entlang der $C_2$-Achse $z$, seine Atome liegen in der
$yz$-Ebene.
```
Reason: the English "with its C=O bond along …" tail after two appositions.

**F113** · Where: ch21_03.tex:314–315 · Severity: should-fix · Pattern: C
Now:
```tex
Ein Atom, das
$C_3$ an seinem Platz lässt, trägt
```
Proposed:
```tex
Ein Atom, das
bei $C_3$ an seinem Platz bleibt, trägt
```
Reason: "ein Atom, das C3 an seinem Platz lässt" first reads as "an atom that leaves C3 in place".

**F114** · Where: ch21_03.tex:332–334 · Severity: should-fix · Pattern: B
Now:
```tex
ergibt
$\Gamma_\mathrm{vib}={}$\val{s213-ch4-vib-t}, die \val{s213-ch4-nvib-w} Schwingungen des
Eingangsabsatzes bei \val{s213-ch4-nfreq-w} verschiedenen Frequenzen.
```
Proposed:
```tex
ergibt
$\Gamma_\mathrm{vib}={}$\val{s213-ch4-vib-t}. Das sind die \val{s213-ch4-nvib-w} Schwingungen des
Eingangsabsatzes, bei \val{s213-ch4-nfreq-w} verschiedenen Frequenzen.
```
Reason: the accusative apposition after the result reads as a second object of "ergibt".

**F115** · Where: ch21_03.tex:349–351 · Severity: should-fix · Pattern: A
Now:
```tex
Die symmetrische Valenzschwingung des Methans ist in jedem Molekül vorhanden und hat,
wie jede andere Normalschwingung, ihre Nullpunktsenergie, mit einer zeitlich unveränderlichen
Unschärfe der Bindungslängen, und sie nimmt Energie auf, wenn das Gas erwärmt wird.
```
Proposed:
```tex
Die symmetrische Valenzschwingung des Methans ist in jedem Molekül vorhanden.
Wie jede andere Normalschwingung hat sie ihre Nullpunktsenergie, verbunden mit einer zeitlich unveränderlichen
Unschärfe der Bindungslängen, und sie nimmt Energie auf, wenn das Gas erwärmt wird.
```
Reason: an insertion inside "hat …", a "mit"-tail and ", und sie" in one 45-word sentence.

**F116** · Where: ch21_03.tex:359–360 · Severity: suggestion · Pattern: C
Now:
```tex
Im einfachsten Bild sind es das Orbital, das ein Elektron abgibt, und
dasjenige, das es aufnimmt.
```
Proposed:
```tex
Im einfachsten Bild sind es das Orbital, aus dem ein Elektron kommt, und
dasjenige, in das es gelangt.
```
Reason: in "das ein Elektron abgibt" and "das es aufnimmt" each "das" can be subject or object.

**F117** · Where: ch21_03.tex:364–365 · Severity: suggestion · Pattern: B
Now:
```tex
Sie ist erlaubt, mit dem
Feld des Lichts entlang $x$, senkrecht zur Molekülebene.
```
Proposed:
```tex
Sie ist erlaubt, und zwar mit dem
Feld des Lichts entlang $x$, also senkrecht zur Molekülebene.
```
Reason: two bare trailing phrases after the verb.

**F118** · Where: ch21_03.tex:371–374 · Severity: should-fix · Pattern: E
Now:
```tex
Weil $\mathrm{g}\times\mathrm{u}=\mathrm{u}$ ist, aber
$\mathrm{g}\times\mathrm{g}=\mathrm{u}\times\mathrm{u}=\mathrm{g}$, wie bei geraden und ungeraden
Funktionen, kann der Integrand nur dann g sein, wenn die beiden Zustände
entgegengesetzte Bezeichnungen tragen.
```
Proposed:
```tex
Wie bei geraden und ungeraden Funktionen ist $\mathrm{g}\times\mathrm{u}=\mathrm{u}$, aber
$\mathrm{g}\times\mathrm{g}=\mathrm{u}\times\mathrm{u}=\mathrm{g}$. Der Integrand kann daher nur dann g sein, wenn die beiden Zustände
entgegengesetzte Bezeichnungen tragen.
```
Reason: a "weil" clause with an elliptical second half and a "wie" tail delays the main clause by 20 words.

**F119** · Where: ch21_03.tex:376–377 · Severity: suggestion · Pattern: C
Now:
```tex
Elektronische
Banden, die die Symmetrie verbietet, erscheinen
```
Proposed:
```tex
Elektronische
Banden, die aus Symmetriegründen verboten sind, erscheinen
```
Reason: "die die" (OS, P3); the relative pronoun is the object.

**F120** · Where: ch21_03.tex:391–393 · Severity: should-fix · Pattern: E
Now:
```tex
sie bezeichnen jedes Orbital und jede
Normalschwingung mit ihrem Symmetrietyp und überspringen, ohne sie zu berechnen, die vielen Integrale,
die die Symmetrie auf null zwingt.
```
Proposed:
```tex
sie bezeichnen jedes Orbital und jede
Normalschwingung mit ihrem Symmetrietyp. Die vielen Integrale, die aus Symmetriegründen null sind,
berechnen sie gar nicht erst.
```
Reason: "sie" (the integrals) comes before its noun, and the sentence ends on "die die".

### ch21_03_practice.tex

**F121** · Where: ch21_03_practice.tex:25–27 · Severity: should-fix · Pattern: B
Now:
```tex
und ordnen Sie den Schwingungen die gemessenen
Grundschwingungen zu, \val{s213-so2-nu1}, \val{s213-so2-nu2} und
\SI{\val{s213-so2-nu3}}{\per\centi\metre};
```
Proposed:
```tex
und ordnen Sie den Schwingungen die gemessenen
Grundschwingungen \val{s213-so2-nu1}, \val{s213-so2-nu2} und
\SI{\val{s213-so2-nu3}}{\per\centi\metre} zu;
```
Reason: §3c and OS's P4: the values name "die gemessenen Grundschwingungen" and stand after the particle "zu".

**F122** · Where: ch21_03_practice.tex:52–53 · Severity: suggestion · Pattern: E
Now:
```tex
die Anzahl der Schwingungen und der verschiedenen
Frequenzen und welche Schwingungen IR- und Raman-aktiv sind.
```
Proposed:
```tex
die Anzahl der Schwingungen und der verschiedenen
Frequenzen, und geben Sie an, welche Schwingungen IR- und Raman-aktiv sind.
```
Reason: an indirect question joined to noun objects of "Bestimmen Sie" (English "find … and which").

### ch21_03_solutions.tex

**F123** · Where: ch21_03_solutions.tex:89–90 · Severity: suggestion · Pattern: B
Now:
```tex
Jedes unbewegte Atom trägt den Charakter von $(x,y,z)$ bei, den von
$\mathrm{T}_2$, $(\val{s213-td-xyz})$, also hat
```
Proposed:
```tex
Jedes unbewegte Atom trägt den Charakter $(\val{s213-td-xyz})$ von $(x,y,z)$ bei, also den von
$\mathrm{T}_2$; damit hat
```
Reason: two appositions after the particle "bei", the second a bare list of values.

**F124** · Where: ch21_03_solutions.tex:103–105 · Severity: should-fix · Pattern: E
Now:
```tex
das sind
\val{s213-ch4-nvib-w} Schwingungen, da E zweifach und jedes $\mathrm{T}_2$ dreifach zählt, bei
\val{s213-ch4-nfreq-w} verschiedenen Frequenzen.
```
Proposed:
```tex
das sind
\val{s213-ch4-nvib-w} Schwingungen bei \val{s213-ch4-nfreq-w} verschiedenen Frequenzen, da E zweifach
und jedes $\mathrm{T}_2$ dreifach zählt.
```
Reason: "bei … Frequenzen" after the "da" clause reads as part of the reason.

**F125** · Where: ch21_03_solutions.tex:116–117 · Severity: should-fix · Pattern: B
Now:
```tex
Jedes unbewegte Atom trägt den Charakter von $(x,y,z)$ bei,
$(\val{s213-c3v-xyz})$, also hat
```
Proposed:
```tex
Jedes unbewegte Atom trägt den Charakter $(\val{s213-c3v-xyz})$ von $(x,y,z)$ bei,
also hat
```
Reason: §3c: the values name "den Charakter" and stand after the particle "bei".

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 5 | 13 | 18 |
| B trailing appositions, formulas or values misplaced (§3c) | 16 | 31 | 47 |
| C nested relatives, participle chains, two-way pronouns | 14 | 16 | 30 |
| D calques | 1 | 11 | 12 |
| E English information order | 5 | 10 | 15 |
| F same stem or word twice | 0 | 1 | 1 |
| G nominal style | 0 | 2 | 2 |
| **Total** | **41** | **84** | **125** |

Paragraphs: 173 units (prose blocks of the three sections separated by blank lines, each figure or table with its
caption, the two parts of the opener, and each practice item and solution counted once; counted by script).
38 contain at least one should-fix: **22.0 %**. With suggestions, 84 units (48.6 %) carry a flag.

Not flagged on purpose: the book's "wir"/"Sie" register; locked terms (Symmetrietyp, Valenzschwingung,
Deformationsschwingung, Darstellungsmatrix, Drehspiegelung); "Wippschwingung"; short comma appositions of a
compound's formula ("Cyanwasserstoff, HCN,") where the sentence stays short; "absorbiert aber nur … % so stark" (a
calque, but correct German); the Jetzt-Sie answers in brackets; alt texts (they follow the strings and figure rules); and the
many sentences I would merely phrase differently.

## Verdict

Chapter 21 is correct, terminologically clean German, and its derivations and worked solutions are easy to follow.
To a German professor it still reads like a careful translation in about one paragraph in five, somewhat more often
than Chapter 10. Two faults dominate: English appositions and tails after the verb ("…, einer Gruppe, die …",
"…, mit der Ordnung …", values after the particle), and relative pronouns that German readers must decode,
above all "die die" in "die Ebene, die die x-Achse enthält" and "Translationen, die die Symmetrietypen … haben",
where either noun can be the subject. The stiffness clusters in the descriptive geometry of 21.1 (axes, planes,
appositive symbols) and in the explanatory prose of 21.2 and 21.3; the practice items and most solutions read
naturally.

## For OS

Every proposed rewrite was checked against `book/src/ch21_*.tex`; each keeps all statements, conditions, signs and
numbers. Four choices of wording deserve OS's eye:

1. **F63** (21.1 solutions, C3v challenge): the English "The rotations combine as turns" is itself terse. The
   proposal "Die Drehungen setzen sich wie Bruchteile einer Umdrehung zusammen" states what the line of products
   shows; OS may prefer a plainer "Für die Drehungen addieren sich die Drehwinkel".
2. **F9** (21.1, identity): "scheint leer" (English "seems empty") becomes "scheint nichts zu bewirken", a slight
   shift from the image to its meaning.
3. **F52** (21.1, allene and D2h): the English "holds no hydrogen atom there" is rendered "hat in dieser Ebene kein
   Wasserstoffatom", reading "there" as the plane into which the reflected hydrogen atom would come.
4. **F87, F89, F91, F95** (21.2, ammonia reflection): "die Ebene durch die x-Achse" replaces "die Ebene, die die
   x-Achse enthält" in four places. A plane through an axis contains it, so the meaning is unchanged;
   "die Ebene, in der die x-Achse liegt" is the longer alternative if OS prefers it.

Rewrites that add a connective the English carries by word order: "dagegen" (F11, F43), "nämlich" (F26, F55, F62),
"und zwar" (F18, F60, F81, F117), "also" (F17, F31), "dann" (F102), "daher" (F60, F118).
