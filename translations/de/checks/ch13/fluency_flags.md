# Fluency flags, Chapter 13 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `translations/de/agents/checker_fluency_de.md`, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/spec/termbase_de_book.md` (sections A and D,
  quantum rows), `translations/de/checks/ch10/fluency_sample_os.md`, CLAUDE.md rules 1–3
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch13_opener.tex`,
  `ch13_01.tex` … `ch13_04.tex`, `ch13_01_practice.tex` … `ch13_04_practice.tex`, `ch13_01_solutions.tex` …
  `ch13_04_solutions.tex` (working copy of 2026-11-24; no Chapter 13 file carries uncommitted edits); English
  counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks.
  Each **Now** was checked by script (Python, written with the Write tool) to be an exact substring that occurs exactly
  once in its file, and each **Where** line range was taken from that check. The same script compared Now and
  Proposed: every `\val`, `\SI`, `\ref`, `\term`, `\index`, `\engl` and every inline formula is kept, and no digit
  string appears in a Proposed that is not already in its Now.
- Pronoun rule (OS, 2026-11-24): no proposal leaves a relative pronoun that can point to two nouns or be read as
  subject or object. Several flags remove such pronouns that the translation already had ("die die", "die sie",
  "die es").
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains and ambiguous relative pronouns; (D) calques;
  (E) English information order; (F) the same stem twice; (G) nominal style.

## Flags

### ch13_opener.tex

**F1** · Where: ch13_opener.tex:6–7 · Severity: suggestion · Pattern: F
Now:
```tex
Dunkle Linien im Sonnenlicht verraten das Natrium in der Sonnenatmosphäre, und
Elektronen, die auf einen Kristall treffen
```
Proposed:
```tex
Dunkle Linien im Sonnenlicht zeigen das Natrium in der Sonnenatmosphäre an.
Elektronen, die auf einen Kristall treffen
```
Reason: "verrät" and "verraten" in consecutive sentences, and a third fact chained with ", und".

### ch13_01.tex

**F2** · Where: ch13_01.tex:6 · Severity: suggestion · Pattern: B
Now:
```tex
sie rückt daher in einer Periodendauer um eine Wellenlänge vor, $v=\lambda\nu$. Weil
```
Proposed:
```tex
sie rückt daher in einer Periodendauer um eine Wellenlänge vor ($v=\lambda\nu$). Weil
```
Reason: the formula trails after the verb particle "vor".

**F3** · Where: ch13_01.tex:13 · Severity: suggestion · Pattern: A
Now:
```tex
zweite der zeitliche Verlauf der Welle an einem Ort, und zusammen legen sie fest, wie schnell sich
```
Proposed:
```tex
zweite der zeitliche Verlauf der Welle an einem Ort. Zusammen legen sie fest, wie schnell sich
```
Reason: two observations and their consequence in one ", und" chain.

**F4** · Where: ch13_01.tex:14–15 · Severity: should-fix · Pattern: B
Now:
```tex
Auch Licht ist eine Welle, und daher beschreiben dieselben wenigen Größen,
Wellenlänge, Frequenz und Geschwindigkeit, jede Messung an Licht in diesem Kapitel.
```
Proposed:
```tex
Auch Licht ist eine Welle. Daher beschreiben dieselben wenigen Größen jede
Messung an Licht in diesem Kapitel: Wellenlänge, Frequenz und Geschwindigkeit.
```
Reason: the inserted list separates subject and object; the reader holds "beschreiben" open for ten words.

**F5** · Where: ch13_01.tex:31 · Severity: suggestion · Pattern: D
Now:
```tex
liefert die andere Hälfte der Geschichte.
```
Proposed:
```tex
liefert das zweite Bild.
```
Reason: "die andere Hälfte der Geschichte" renders "the other half of the story"; the next paragraph speaks of "die beiden Bilder".

**F6** · Where: ch13_01.tex:32–33 · Severity: suggestion · Pattern: A
Now:
```tex
senkt sich, während Wellenberge und Wellentäler unter ihr hindurchlaufen, und eine Aufzeichnung ihrer
Höhe gegen die Zeit ist
```
Proposed:
```tex
senkt sich, während Wellenberge und Wellentäler unter ihr hindurchlaufen. Eine Aufzeichnung ihrer
Höhe gegen die Zeit ist
```
Reason: the definition of the time record is a new statement, not a continuation.

**F7** · Where: ch13_01.tex:44–45 · Severity: should-fix · Pattern: B
Now:
```tex
Die Uhr zeigt dann
\val{s131-lk-n10} Periodendauern an, \SI{\val{s131-lk-t10}}{\second}, was wieder
```
Proposed:
```tex
Die Uhr zeigt dann nach
\val{s131-lk-n10} Periodendauern \SI{\val{s131-lk-t10}}{\second} an, was wieder
```
Reason: the time the clock shows trails after "an" as an apposition to the number of periods.

**F8** · Where: ch13_01.tex:49–50 · Severity: suggestion · Pattern: B
Now:
```tex
Wir schreiben sie als $y(x,t)$, die Auslenkung der
Oberfläche am Ort $x$ zur Zeit $t$.
```
Proposed:
```tex
Wir schreiben diese Auslenkung der
Oberfläche am Ort $x$ zur Zeit $t$ als $y(x,t)$.
```
Reason: trailing apposition; German names the quantity first and the symbol last.

**F9** · Where: ch13_01.tex:97–99 · Severity: should-fix · Pattern: B
Now:
```tex
Höhe an der Boje, $x=\SI{\val{s131-lk-xb}}{\metre}$,
  gegen die Zeit. Der Punkt in (a) markiert einen Wellenberg, der die Boje bei
  $t=\SI{\val{s131-lk-tc}}{\second}$ erreicht, den Punkt in (b).
```
Proposed:
```tex
Höhe an der Boje ($x=\SI{\val{s131-lk-xb}}{\metre}$)
  gegen die Zeit. Der Punkt in (a) markiert einen Wellenberg, der die Boje bei
  $t=\SI{\val{s131-lk-tc}}{\second}$ erreicht (Punkt in (b)).
```
Reason: "erreicht, den Punkt in (b)" reads as a second object of "erreicht".

**F10** · Where: ch13_01.tex:118–119 · Severity: suggestion · Pattern: B
Now:
```tex
Periodendauer um eine Wellenlänge vorgerückt, $\Delta x=\lambda$ in $\Delta t=T$, und mit
$\nu=1/T$ gilt
```
Proposed:
```tex
Periodendauer um eine Wellenlänge vorgerückt ($\Delta x=\lambda$ in $\Delta t=T$). Mit
$\nu=1/T$ gilt
```
Reason: formulas after the participle, then ", und mit" starts the next step.

**F11** · Where: ch13_01.tex:125–126 · Severity: suggestion · Pattern: B
Now:
```tex
=\SI{\val{s131-lk-v}}{\metre\per\second}$,
dieselbe Geschwindigkeit, die wir gefunden haben, als wir dem einzelnen Wellenberg gefolgt sind.
```
Proposed:
```tex
=\SI{\val{s131-lk-v}}{\metre\per\second}$.
Das ist dieselbe Geschwindigkeit, die wir gefunden haben, als wir dem einzelnen Wellenberg gefolgt sind.
```
Reason: ", dieselbe Geschwindigkeit, die" is the trailing apposition the role file names.

**F12** · Where: ch13_01.tex:130–131 · Severity: suggestion · Pattern: B
Now:
```tex
weil in jeder Sekunde doppelt so viele Wellenberge,
jeder mit derselben Geschwindigkeit, an einem festen Punkt vorbeiziehen.
```
Proposed:
```tex
weil in jeder Sekunde doppelt so viele Wellenberge
mit derselben Geschwindigkeit an einem festen Punkt vorbeiziehen.
```
Reason: the English absolute construction "each at the same speed" interrupts subject and verb.

**F13** · Where: ch13_01.tex:132–134 · Severity: should-fix · Pattern: A
Now:
```tex
Auf einer Saite legen die
Spannung und die Masse pro Längeneinheit der Saite die Geschwindigkeit fest, und sie ist für jede
Wellenlänge gleich;
```
Proposed:
```tex
Auf einer Saite legen ihre
Spannung und ihre Masse pro Längeneinheit die Geschwindigkeit fest; diese ist für jede
Wellenlänge gleich;
```
Reason: after ", und" the pronoun "sie" can mean Spannung, Masse or Geschwindigkeit; "Saite … der Saite" twice.

**F14** · Where: ch13_01.tex:143–144 · Severity: suggestion · Pattern: D
Now:
```tex
Die Wellenlänge eines Lichts legt folglich seine Frequenz fest,
und beide sind austauschbare Kennzeichen desselben Lichts.
```
Proposed:
```tex
Die Wellenlänge von Licht legt folglich seine Frequenz fest;
beide sind austauschbare Kennzeichen desselben Lichts.
```
Reason: "eines Lichts" renders "a wavelength of light"; German uses Licht without an article here.

**F15** · Where: ch13_01.tex:160–161 · Severity: should-fix · Pattern: B
Now:
```tex
Der Faktor $2\pi/\lambda$ in der Momentaufnahme, der Winkelzuwachs pro Meter, kommt so häufig vor,
dass er einen eigenen Namen trägt, die \term{Kreiswellenzahl}
```
Proposed:
```tex
Der Faktor $2\pi/\lambda$ in der Momentaufnahme ist der Winkelzuwachs pro Meter. Er kommt so häufig vor,
dass er einen eigenen Namen trägt: die \term{Kreiswellenzahl}
```
Reason: two appositions, one between subject and verb and one after the verb, carry the definition.

**F16** · Where: ch13_01.tex:200 · Severity: suggestion · Pattern: B
Now:
```tex
Winkel $kx-\omega t$ einen festen Wert behält, $\pi/2$ für den Wellenberg, dem wir gefolgt sind.
```
Proposed:
```tex
Winkel $kx-\omega t$ einen festen Wert behält; für den Wellenberg, dem wir gefolgt sind, ist das $\pi/2$.
```
Reason: the value trails after the verb of the relative clause.

**F17** · Where: ch13_01.tex:202 · Severity: suggestion · Pattern: B
Now:
```tex
nur dann ein Wellenberg, wenn $kx$ um denselben Betrag wächst, $k\,\Delta x=\omega\,\Delta t$. Der
```
Proposed:
```tex
nur dann ein Wellenberg, wenn $kx$ um denselben Betrag wächst ($k\,\Delta x=\omega\,\Delta t$). Der
```
Reason: formula after the verb, as in the English.

**F18** · Where: ch13_01.tex:218 · Severity: suggestion · Pattern: D
Now:
```tex
$t$ aufzutauchen, und die Ableitungen der Welle kommen ohne überzählige Faktoren heraus.
```
Proposed:
```tex
$t$ aufzutauchen, und die Ableitungen der Welle enthalten keine überzähligen Faktoren.
```
Reason: "kommen … heraus" renders "come out".

**F19** · Where: ch13_01.tex:223–225 · Severity: should-fix · Pattern: B
Now:
```tex
Dieselbe Welle, mit $\lambda$ und $T$ geschrieben,
$A\sin(2\pi x/\lambda-2\pi t/T)$, ergibt $-(2\pi A/T)\cos(2\pi x/\lambda-2\pi t/T)$, mit dem Faktor
$2\pi$ wieder vorn.
```
Proposed:
```tex
Schreiben wir dieselbe Welle mit $\lambda$ und $T$ als
$A\sin(2\pi x/\lambda-2\pi t/T)$, so ergibt sich $-(2\pi A/T)\cos(2\pi x/\lambda-2\pi t/T)$, mit dem Faktor
$2\pi$ wieder vorn.
```
Reason: a participle and a formula stand between subject and verb; the subject "Welle" does not itself "ergeben".

**F20** · Where: ch13_01.tex:230–231 · Severity: suggestion · Pattern: A
Now:
```tex
sondern zwei Zählweisen derselben Bewegung, Radiant pro
Sekunde gegenüber Schwingungen pro Sekunde, und sie unterscheiden sich um den Faktor $2\pi$ aus
```
Proposed:
```tex
sondern zwei Zählweisen derselben Bewegung (Radiant pro
Sekunde gegenüber Schwingungen pro Sekunde). Sie unterscheiden sich um den Faktor $2\pi$ aus
```
Reason: apposition, then ", und sie" chains a new statement to it.

**F21** · Where: ch13_01.tex:232 · Severity: suggestion · Pattern: D
Now:
```tex
Die stärkere gelbe Natriumlinie von oben hat
```
Proposed:
```tex
Die stärkere gelbe Natriumlinie aus dem Kurzbeispiel hat
```
Reason: "von oben" renders "from above".

**F22** · Where: ch13_01.tex:256–258 · Severity: suggestion · Pattern: G
Now:
```tex
Eine Länge in Metern wird durch
Multiplikation mit 100 zu einer Länge in Zentimetern, ein Wert in $\mathrm{m^{-1}}$ dagegen durch
Division durch 100 zu einem Wert in $\mathrm{cm^{-1}}$, weil
```
Proposed:
```tex
Eine Länge in Metern multiplizieren
wir mit 100, um sie in Zentimetern anzugeben, einen Wert in $\mathrm{m^{-1}}$ dagegen teilen wir
durch 100, um ihn in $\mathrm{cm^{-1}}$ anzugeben, weil
```
Reason: "wird durch Multiplikation … zu", "durch Division durch" is nominal; the verbs say it directly.

**F23** · Where: ch13_01.tex:262–266 · Severity: should-fix · Pattern: B
Now:
```tex
Die Wellenzahl ist proportional zur Frequenz, denn Division beider Seiten von
Gl.~\ref{eq-ch13-wav-light} durch $c\lambda$ ergibt $\tilde{\nu}=\nu/c$. Die Frequenz der
Natriumlinie,
$\val{s131-na-nu-m}\times10^{\val{s131-na-nu-e}}\ \mathrm{s^{-1}}$, geteilt durch
$c=\val{s131-c-cm}\times10^{\val{s131-c-cm-e}}\ \mathrm{cm\,s^{-1}}$, ergibt dieselbe Wellenzahl.
```
Proposed:
```tex
Die Wellenzahl ist proportional zur Frequenz: Teilen wir beide Seiten von
Gl.~\ref{eq-ch13-wav-light} durch $c\lambda$, so ergibt sich $\tilde{\nu}=\nu/c$. Teilen wir die Frequenz
$\val{s131-na-nu-m}\times10^{\val{s131-na-nu-e}}\ \mathrm{s^{-1}}$ der Natriumlinie durch
$c=\val{s131-c-cm}\times10^{\val{s131-c-cm-e}}\ \mathrm{cm\,s^{-1}}$, so erhalten wir dieselbe Wellenzahl.
```
Reason: a value apposition and a participle phrase separate "Die Frequenz" from "ergibt"; nominal "Division".

**F24** · Where: ch13_01.tex:266–268 · Severity: suggestion · Pattern: C
Now:
```tex
Ein
gegen die Wellenzahl aufgetragenes Spektrum ist daher ein gegen die Frequenz aufgetragenes Spektrum in
einer anderen Einheit, mit Zahlen von handlicher Größe.
```
Proposed:
```tex
Ein
Spektrum gegen die Wellenzahl ist daher ein Spektrum gegen die Frequenz in
einer anderen Einheit, mit Zahlen von handlicher Größe.
```
Reason: two participle groups before their nouns in one short sentence.

**F25** · Where: ch13_01.tex:273–274 · Severity: suggestion · Pattern: B
Now:
```tex
unterscheiden sich um den Faktor $2\pi$, $k=2\pi\tilde{\nu}$, und werden üblicherweise in
verschiedenen Einheiten angegeben, $k$ in
```
Proposed:
```tex
unterscheiden sich um den Faktor $2\pi$ ($k=2\pi\tilde{\nu}$) und werden üblicherweise in
verschiedenen Einheiten angegeben: $k$ in
```
Reason: formula in commas between two verbs, then a list tail without a colon.

**F26** · Where: ch13_01.tex:284–285 · Severity: should-fix · Pattern: B
Now:
```tex
Die Sekunde ist über die Frequenz der Mikrowellenstrahlung definiert, die Caesium-133-Atome in einer
Atomuhr absorbieren, $\Delta\nu_\mathrm{Cs}$; sie ist exakt auf \val{s131-cs-hz}~Hz festgelegt
```
Proposed:
```tex
Die Sekunde ist über die Frequenz $\Delta\nu_\mathrm{Cs}$ der Mikrowellenstrahlung definiert, die Caesium-133-Atome in einer
Atomuhr absorbieren. Diese Frequenz ist exakt auf \val{s131-cs-hz}~Hz festgelegt
```
Reason: OS's P4: the symbol trails after a relative clause; "sie" can mean Sekunde, Frequenz or Strahlung.

**F27** · Where: ch13_01.tex:311–313 · Severity: should-fix · Pattern: C
Now:
```tex
Sie unterscheidet sich nur durch eine etwa
$\val{s131-cs-na-m}\times10^{\val{s131-cs-na-e}}$-mal so lange Wellenlänge, die sie unter die
Mikrowellen einreiht.
```
Proposed:
```tex
Sie unterscheidet sich nur durch eine etwa
$\val{s131-cs-na-m}\times10^{\val{s131-cs-na-e}}$-mal so lange Wellenlänge und gehört deshalb zu den
Mikrowellen.
```
Reason: in "die sie" both pronouns are feminine singular; either can be read as the subject.

**F28** · Where: ch13_01.tex:337–338 · Severity: suggestion · Pattern: C
Now:
```tex
Zwei Quellen, die im Gleichtakt schwingen, etwa zwei Stäbe, die mit derselben Frequenz auf einen
Teich tippen, legen dieses Muster im Raum fest.
```
Proposed:
```tex
Zwei Quellen, die im Gleichtakt schwingen, legen dieses Muster im Raum fest; das können etwa zwei
Stäbe sein, die mit derselben Frequenz auf einen Teich tippen.
```
Reason: two relative clauses and an example (20 words) before the verb.

**F29** · Where: ch13_01.tex:339–341 · Severity: should-fix · Pattern: B
Now:
```tex
empfängt Wellen, die verschieden lange Wege zurückgelegt haben, und ihr
\term{Gangunterschied} (engl. \engl{\textit{path difference}}), $\Delta s=|s_2-s_1|$, entscheidet darüber,
wie sie ankommen.
```
Proposed:
```tex
empfängt Wellen, die verschieden lange Wege zurückgelegt haben. Wie sie ankommen, entscheidet ihr
\term{Gangunterschied} (engl. \engl{\textit{path difference}}) $\Delta s=|s_2-s_1|$.
```
Reason: "ihr" can point to the point or to the waves; gloss and formula in commas sit between subject and verb.

**F30** · Where: ch13_01.tex:341–342 · Severity: suggestion · Pattern: B
Now:
```tex
Ist $\Delta s$ eine ganze Zahl von Wellenlängen, $\Delta s=n\lambda$, wobei
$n=0,1,2,\ldots$ die Wellenlängen zählt, so kommen
```
Proposed:
```tex
Ist $\Delta s$ eine ganze Zahl von Wellenlängen ($\Delta s=n\lambda$, wobei
$n=0,1,2,\ldots$ die Wellenlängen zählt), so kommen
```
Reason: formula and "wobei" clause delay the "so" of the condition.

**F31** · Where: ch13_01.tex:347–348 · Severity: suggestion · Pattern: B
Now:
```tex
Wasserwellen der Wellenlänge \SI{\val{s131-rp-lam}}{\centi\metre}, ein von uns gewählter Wert, zeigen
beide Fälle.
```
Proposed:
```tex
Wasserwellen der von uns gewählten Wellenlänge \SI{\val{s131-rp-lam}}{\centi\metre} zeigen
beide Fälle.
```
Reason: the afterthought ", ein von uns gewählter Wert," splits subject and verb.

**F32** · Where: ch13_01.tex:360–361 · Severity: should-fix · Pattern: E
Now:
```tex
Licht aus zwei Quellen im Gleichtakt interferiert auf dieselbe Weise, und
ebenso, wie Abschnitt~\ref{sec-ch13-matterwaves} zeigt, Elektronen.
```
Proposed:
```tex
Auf dieselbe Weise interferiert Licht aus zwei Quellen im Gleichtakt und,
wie Abschnitt~\ref{sec-ch13-matterwaves} zeigt, auch Elektronen.
```
Reason: the English ellipsis "and so … do electrons" leaves "Elektronen" without a verb at the end.

**F33** · Where: ch13_01.tex:382–384 · Severity: should-fix · Pattern: B
Now:
```tex
Das verbleibende Muster
läuft nicht, sondern steht an seinem Platz, mit Punkten, die sich nie bewegen, den \term{Knoten}, und
Punkten dazwischen, die mit der größten Amplitude schwingen.
```
Proposed:
```tex
Das verbleibende Muster
läuft nicht, sondern steht an seinem Platz. Einige Punkte bewegen sich nie; das sind die \term{Knoten}.
Die Punkte dazwischen schwingen mit der größten Amplitude.
```
Reason: the defined term is a dative apposition inside a "mit …, und …" tail.

**F34** · Where: ch13_01.tex:389–390 · Severity: suggestion · Pattern: D
Now:
```tex
Ihre Form, $\sin kx$, bleibt fest, und nur ihre Größe schwingt über
$\cos\omega t$ in der Zeit;
```
Proposed:
```tex
Ihre Form $\sin kx$ bleibt fest, und nur ihre Größe schwingt mit
$\cos\omega t$ in der Zeit;
```
Reason: "schwingt über" renders "swings through"; the formula at its noun needs no commas.

**F35** · Where: ch13_01.tex:399 · Severity: suggestion · Pattern: B
Now:
```tex
Eine \SI{\val{s131-st-L}}{\metre} lange Saite, eine von uns gewählte Länge, trägt stehende Wellen der
```
Proposed:
```tex
Eine Saite der von uns gewählten Länge \SI{\val{s131-st-L}}{\metre} trägt stehende Wellen der
```
Reason: as F31.

**F36** · Where: ch13_01.tex:407–408 · Severity: suggestion · Pattern: B
Now:
```tex
Für eine Wellengeschwindigkeit von \SI{\val{s131-st-v}}{\metre\per\second} auf unserer
Saite, ebenfalls ein gewählter Wert, betragen
```
Proposed:
```tex
Für eine ebenfalls gewählte Wellengeschwindigkeit von \SI{\val{s131-st-v}}{\metre\per\second} auf unserer
Saite betragen
```
Reason: as F31.

**F37** · Where: ch13_01.tex:429–430 · Severity: suggestion · Pattern: D
Now:
```tex
dessen Bereiche von den längsten zu den kürzesten
Wellen benannt sind: Radiowellen,
```
Proposed:
```tex
dessen Bereiche, von den längsten zu den kürzesten
Wellen, so heißen: Radiowellen,
```
Reason: "von … benannt sind" first reads as "named by the longest waves".

**F38** · Where: ch13_01.tex:451–454 · Severity: should-fix · Pattern: B
Now:
```tex
Die
Röntgenstrahlung, mit der Laborgeräte die Atome in Kristallen lokalisieren, die
K$\alpha_1$-Linie des Kupfers, liegt nahe am kurzen Ende, bei
\SI{\val{s131-cu-nm}}{\nano\metre}.
```
Proposed:
```tex
Nahe
am kurzen Ende liegt bei \SI{\val{s131-cu-nm}}{\nano\metre} die K$\alpha_1$-Linie des Kupfers;
mit dieser Röntgenstrahlung lokalisieren Laborgeräte die Atome in Kristallen.
```
Reason: relative clause and apposition (16 words) between subject and verb, then the value trails.

### ch13_01_practice.tex

**F39** · Where: ch13_01_practice.tex:7 · Severity: suggestion · Pattern: C
Now:
```tex
Röntgengeräte im Labor, die die Atome in Kristallen lokalisieren,
```
Proposed:
```tex
Röntgengeräte im Labor, mit denen sich die Atome in Kristallen lokalisieren lassen,
```
Reason: "die die Atome": both nouns are plural, so either can be read as the subject.

### ch13_01_solutions.tex

**F40** · Where: ch13_01_solutions.tex:52 · Severity: suggestion · Pattern: B
Now:
```tex
Bei $t=0$ liegt der Winkel, \val{s131-p4b-kx}, oberhalb von $\pi/2$, und er nimmt mit der Zeit ab.
```
Proposed:
```tex
Bei $t=0$ ist der Winkel gleich \val{s131-p4b-kx} und damit größer als $\pi/2$; er nimmt mit der Zeit ab.
```
Reason: a bare number in commas reads as an English apposition.

**F41** · Where: ch13_01_solutions.tex:90 · Severity: suggestion · Pattern: D
Now:
```tex
weil der Kosinus für einen Winkel und dessen Negatives gleich ist.
```
Proposed:
```tex
weil der Kosinus für einen Winkel und für den entgegengesetzten Winkel denselben Wert hat.
```
Reason: "dessen Negatives" renders "its negative".

**F42** · Where: ch13_01_solutions.tex:109–110 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s131-c2-x4}}{\metre} von einem Erreger entfernt, im Abstand von
\SI{\val{s131-c2-half}}{\metre}, einer halben Wellenlänge.
```
Proposed:
```tex
\SI{\val{s131-c2-x4}}{\metre} von einem Erreger entfernt; benachbarte Punkte liegen
\SI{\val{s131-c2-half}}{\metre} auseinander, also eine halbe Wellenlänge.
```
Reason: "im Abstand von" has no noun to attach to after "entfernt"; the reader cannot tell whose spacing it is.

### ch13_02.tex

**F43** · Where: ch13_02.tex:12–13 · Severity: suggestion · Pattern: A
Now:
```tex
verteilt, und für einen
Kasten bei \SI{\val{s132-Troom}}{\kelvin} entfallen nach ihr allein
```
Proposed:
```tex
verteilt. Für einen
Kasten bei \SI{\val{s132-Troom}}{\kelvin} entfallen danach allein
```
Reason: the prediction and its number are two statements; "nach ihr" points back over a clause.

**F44** · Where: ch13_02.tex:15–16 · Severity: should-fix · Pattern: B
Now:
```tex
wie das richtige, weiter unten angegebene Gesetz für einen Kasten ergibt, der so
heiß ist wie die Oberfläche der Sonne, \SI{\val{s132-Tsun}}{\kelvin}.
```
Proposed:
```tex
wie das richtige Gesetz (weiter unten) für einen Kasten ergibt, der so
heiß ist wie die Oberfläche der Sonne (\SI{\val{s132-Tsun}}{\kelvin}).
```
Reason: the temperature trails after the relative clause; a participle pair stands before "Gesetz".

**F45** · Where: ch13_02.tex:23–24 · Severity: should-fix · Pattern: C
Now:
```tex
Portionen von $h\nu$ lassen die kurzen Wellen verhungern, die die klassische Physik überfüttert, und
sie legen die Wellenlänge fest,
```
Proposed:
```tex
Portionen von $h\nu$ lassen die kurzen Wellen verhungern, die in der klassischen Physik überfüttert werden.
Die Portionen legen außerdem die Wellenlänge fest,
```
Reason: "die die" (OS, P3), and after ", und" the "sie" can be the waves or the packets.

**F46** · Where: ch13_02.tex:38 · Severity: suggestion · Pattern: D
Now:
```tex
Die Wände senden auch aus, und die wenige Strahlung,
```
Proposed:
```tex
Die Wände strahlen auch selbst, und die wenige Strahlung,
```
Reason: "aussenden" needs an object in German; "also emit" is intransitive only in English.

**F47** · Where: ch13_02.tex:45–46 · Severity: suggestion · Pattern: E
Now:
```tex
Durch ein kleines Fenster verbunden, das nur diese Wellenlänge durchlässt, würden sie
Strahlung austauschen,
```
Proposed:
```tex
Verbände man sie durch ein kleines Fenster, das nur diese Wellenlänge durchlässt, so würden sie
Strahlung austauschen,
```
Reason: a fronted participle with a relative clause renders "Connected by a small window that …".

**F48** · Where: ch13_02.tex:49–50 · Severity: should-fix · Pattern: C
Now:
```tex
eine universelle Funktion allein der Wellenlänge und der Temperatur, die
jede richtige Theorie wiedergeben muss.
```
Proposed:
```tex
eine universelle Funktion allein der Wellenlänge und der Temperatur.
Jede richtige Theorie muss diese Funktion wiedergeben.
```
Reason: "die" can point to Temperatur or Funktion, and "jede richtige Theorie" can be read as subject or object.

**F49** · Where: ch13_02.tex:53–54 · Severity: should-fix · Pattern: B
Now:
```tex
(Abschnitt~\ref{sec-ch13-waves}), jede ein Muster des elektrischen Felds, das zwischen die Wände
passt.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch13-waves}). Jede von ihnen ist ein Muster des elektrischen Felds, das zwischen die Wände
passt.
```
Reason: "jede ein Muster" is the English absolute "each a pattern", without a verb.

**F50** · Where: ch13_02.tex:60 · Severity: should-fix · Pattern: B
Now:
```tex
Wellenlängeneinheit, ein Ergebnis, das wir ohne Herleitung angeben.
```
Proposed:
```tex
Wellenlängeneinheit; dieses Ergebnis geben wir ohne Herleitung an.
```
Reason: ", ein Ergebnis, das" is the trailing apposition the role file names.

**F51** · Where: ch13_02.tex:64–65 · Severity: should-fix · Pattern: B
Now:
```tex
Die klassische Physik sagt auch, wie viel Energie jede stehende Welle enthält, und zwar über eine
Regel, die wir ohne Herleitung angeben, den \term{Gleichverteilungssatz} (Äquipartitionstheorem). Er
```
Proposed:
```tex
Die klassische Physik sagt auch, wie viel Energie jede stehende Welle enthält, und zwar über den
\term{Gleichverteilungssatz} (Äquipartitionstheorem), den wir ohne Herleitung angeben. Er
```
Reason: the defined term trails after a relative clause as an apposition to "Regel".

**F52** · Where: ch13_02.tex:79–81 · Severity: should-fix · Pattern: C
Now:
```tex
ist die
Energie pro Volumeneinheit, die die Strahlung mit Wellenlängen zwischen $\lambda$ und
$\lambda+\mathrm{d}\lambda$ trägt.
```
Proposed:
```tex
ist die
Energie pro Volumeneinheit, die auf Strahlung mit Wellenlängen zwischen $\lambda$ und
$\lambda+\mathrm{d}\lambda$ entfällt.
```
Reason: in "die die Strahlung … trägt" both are feminine singular; either can be the subject.

**F53** · Where: ch13_02.tex:81–83 · Severity: should-fix · Pattern: G
Now:
```tex
Die Integration von Gl.~\ref{eq-ch13-pho-rj} von
\SI{\val{s132-vis-lo}}{\nano\metre} bis \SI{\val{s132-vis-hi}}{\nano\metre}, wobei das Integral von
$\lambda^{-4}$ gleich $-\lambda^{-3}/3$ ist, ergibt die sichtbare Energie aus dem ersten Absatz.
```
Proposed:
```tex
Integrieren wir Gl.~\ref{eq-ch13-pho-rj} von
\SI{\val{s132-vis-lo}}{\nano\metre} bis \SI{\val{s132-vis-hi}}{\nano\metre}, so erhalten wir die sichtbare Energie aus dem ersten Absatz;
dabei ist das Integral von $\lambda^{-4}$ gleich $-\lambda^{-3}/3$.
```
Reason: nominal subject "Die Integration" with a "wobei" clause between it and its verb.

**F54** · Where: ch13_02.tex:86–87 · Severity: suggestion · Pattern: F
Now:
```tex
weil
$-\lambda^{-3}/3$ über alle Grenzen wächst, wenn
```
Proposed:
```tex
weil
$-\lambda^{-3}/3$ unbeschränkt wächst, wenn
```
Reason: "über alle Grenzen" twice in one sentence.

**F55** · Where: ch13_02.tex:98 · Severity: suggestion · Pattern: B
Now:
```tex
die Energien $0, h\nu, 2h\nu, \ldots$ annehmen, gemessen von ihrem tiefsten Niveau aus, also
```
Proposed:
```tex
von ihrem tiefsten Niveau aus gemessen die Energien $0, h\nu, 2h\nu, \ldots$ annehmen, also
```
Reason: the participle trails after the verb and splits the energies from "also $E=nh\nu$".

**F56** · Where: ch13_02.tex:104–105 · Severity: suggestion · Pattern: B
Now:
```tex
(Abschnitt~\ref{sec-ch11-collisions}),
hier pro Welle mit $k_\mathrm{B}T$ statt pro Mol mit $RT$ geschrieben.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch11-collisions});
wir schreiben ihn hier pro Welle mit $k_\mathrm{B}T$ statt pro Mol mit $RT$.
```
Reason: trailing participle afterthought.

**F57** · Where: ch13_02.tex:121–122 · Severity: should-fix · Pattern: B
Now:
```tex
Multiplizieren wir die Zahl der stehenden Wellen, $8\pi/\lambda^4$, mit dieser mittleren Energie,
mit $\nu=c/\lambda$ (Gl.~\ref{eq-ch13-wav-light}), so erhalten wir
```
Proposed:
```tex
Multiplizieren wir die Zahl $8\pi/\lambda^4$ der stehenden Wellen mit dieser mittleren Energie
und setzen $\nu=c/\lambda$ ein (Gl.~\ref{eq-ch13-wav-light}), so erhalten wir
```
Reason: two "mit" in a row with different meanings; the formula belongs at "Zahl" (§3c).

**F58** · Where: ch13_02.tex:152–153 · Severity: suggestion · Pattern: A
Now:
```tex
gab 1901 eine ausführlichere Darstellung,
und er erhielt den Nobelpreis für Physik 1918
```
Proposed:
```tex
gab 1901 eine ausführlichere Darstellung.
Den Nobelpreis für Physik 1918 erhielt er
```
Reason: three facts in one ", und er" chain.

**F59** · Where: ch13_02.tex:170–171 · Severity: suggestion · Pattern: B
Now:
```tex
Die Wellenlänge des Maximums, $\lambda_\mathrm{max}$, ist
umgekehrt proportional
```
Proposed:
```tex
Die Wellenlänge $\lambda_\mathrm{max}$ des Maximums ist
umgekehrt proportional
```
Reason: comma apposition of a symbol; at its noun it needs no commas (§3c).

**F60** · Where: ch13_02.tex:205–206 · Severity: suggestion · Pattern: B
Now:
```tex
Die Quotientenregel aus Abschnitt~\ref{sec-ch00-calculus},
$(u/v)'=(u'v-uv')/v^2$, ergibt mit
```
Proposed:
```tex
Die Quotientenregel
$(u/v)'=(u'v-uv')/v^2$ aus Abschnitt~\ref{sec-ch00-calculus} ergibt mit
```
Reason: the formula names the rule and belongs at it, not after the reference.

**F61** · Where: ch13_02.tex:211–212 · Severity: suggestion · Pattern: G
Now:
```tex
Division beider Seiten durch
$x^4\mathrm{e}^x$ lässt $5(\mathrm{e}^x-1)/\mathrm{e}^x=x$ übrig, und da
```
Proposed:
```tex
Teilen wir beide Seiten durch
$x^4\mathrm{e}^x$, so bleibt $5(\mathrm{e}^x-1)/\mathrm{e}^x=x$ übrig, und da
```
Reason: nominal "Division … lässt übrig"; stil_de §3a asks to name the operation as a verb.

**F62** · Where: ch13_02.tex:223–224 · Severity: suggestion · Pattern: D
Now:
```tex
bis das Intervall schmaler ist als
die benötigten Stellen.
```
Proposed:
```tex
bis das Intervall schmal genug für
die benötigten Stellen ist.
```
Reason: an interval cannot be "schmaler als Stellen"; literal rendering of "narrower than the digits needed".

**F63** · Where: ch13_02.tex:257–258 · Severity: suggestion · Pattern: D
Now:
```tex
Astronomen geben einem Stern eine
\term{Effektivtemperatur} $T_\mathrm{eff}$, die Temperatur eines schwarzen Körpers, der pro
```
Proposed:
```tex
Astronomen ordnen einem Stern eine
\term{Effektivtemperatur} $T_\mathrm{eff}$ zu: die Temperatur eines schwarzen Körpers, der pro
```
Reason: "einem Stern eine Temperatur geben" renders "give a star"; the definition follows better after a colon.

**F64** · Where: ch13_02.tex:260 · Severity: suggestion · Pattern: B
Now:
```tex
das Wiensche Gesetz auf drei Sterne an, die Sonne und zwei Sterne des Sternbilds Orion, von denen
```
Proposed:
```tex
das Wiensche Gesetz auf drei Sterne an: die Sonne und zwei Sterne des Sternbilds Orion, von denen
```
Reason: the list after the verb particle reads as an apposition; a colon marks it as the answer.

**F65** · Where: ch13_02.tex:310–311 · Severity: suggestion · Pattern: E
Now:
```tex
Das Maximum der Sonne pro Wellenlängeneinheit, bei \SI{\val{s132-lm-sun}}{\nano\metre}, liegt im
Grünen, und doch ist Sonnenlicht weiß.
```
Proposed:
```tex
Pro Wellenlängeneinheit liegt das Maximum der Sonne bei \SI{\val{s132-lm-sun}}{\nano\metre} im
Grünen, und doch ist Sonnenlicht weiß.
```
Reason: the known frame first, the value in its place, no commas around it.

**F66** · Where: ch13_02.tex:328–331 · Severity: should-fix · Pattern: A
Now:
```tex
des Maximalwerts der Kurve von ihr ab,
und die größte Abweichung, beim letzten Punkt (\SI{\val{s132-firas-wdev}}{\per\centi\metre}), beträgt
$\val{s132-firas-dev-m}\times10^{\val{s132-firas-dev-e}}$, in guter Übereinstimmung mit einer
einzigen Temperatur.
```
Proposed:
```tex
des Maximalwerts der Kurve von ihr ab.
Beim letzten Punkt (\SI{\val{s132-firas-wdev}}{\per\centi\metre}) ist die Abweichung am größten; sie beträgt
$\val{s132-firas-dev-m}\times10^{\val{s132-firas-dev-e}}$. Beides ist in guter Übereinstimmung mit einer
einzigen Temperatur.
```
Reason: three values, an insertion between subject and verb and a trailing "in guter Übereinstimmung" in one chain.

**F67** · Where: ch13_02.tex:349–352 · Severity: suggestion · Pattern: B
Now:
```tex
Die
Auftragung in Abbildung~\ref{fig-ch13-pho-cmb}, pro Frequenzeinheit, hat ihr Maximum dagegen bei
\SI{\val{s132-wn-cmb}}{\per\centi\metre}, einer Wellenlänge von \SI{\val{s132-lnu-cmb}}{\milli\metre},
weil
```
Proposed:
```tex
Die
Auftragung pro Frequenzeinheit in Abbildung~\ref{fig-ch13-pho-cmb} hat ihr Maximum dagegen bei
\SI{\val{s132-wn-cmb}}{\per\centi\metre} (einer Wellenlänge von \SI{\val{s132-lnu-cmb}}{\milli\metre}),
weil
```
Reason: two comma insertions in one clause; "pro Frequenzeinheit" belongs to "Auftragung".

**F68** · Where: ch13_02.tex:368–369 · Severity: suggestion · Pattern: A
Now:
```tex
die höher ist als die der Haut,
und die Haut ist nahezu,
```
Proposed:
```tex
die höher ist als die der Haut.
Zudem ist die Haut nahezu,
```
Reason: the two ways the estimate is rough are two statements; the English "in two ways" lists them.

**F69** · Where: ch13_02.tex:375–376 · Severity: should-fix · Pattern: B
Now:
```tex
Die zweite Prüfung der Portionen liefern Elektronen, die Licht aus einem Metall freisetzt, der
\term{photoelektrische Effekt} (Photoeffekt).
```
Proposed:
```tex
Die zweite Prüfung der Portionen ist der \term{photoelektrische Effekt} (Photoeffekt):
Licht setzt Elektronen aus einem Metall frei.
```
Reason: the defined term trails as an apposition and first reads as one to "Metall".

**F70** · Where: ch13_02.tex:378–379 · Severity: suggestion · Pattern: C
Now:
```tex
Eine Spannung zwischen den beiden
Elektroden, die die Elektronen abstößt, lässt nur die schnelleren ankommen.
```
Proposed:
```tex
Eine abstoßende Spannung zwischen den beiden
Elektroden lässt nur die schnelleren Elektronen ankommen.
```
Reason: "die die" after "Elektroden" (OS, P3); the reader first looks for a plural verb.

**F71** · Where: ch13_02.tex:379–382 · Severity: should-fix · Pattern: B
Now:
```tex
Ihre größte kinetische
Energie, $E_\mathrm{k,max}$, wird mit der Gegenspannung $V_\mathrm{s}$ (engl.
\engl{\textit{stopping potential}}, daher der Index s) gemessen, der bremsenden Spannung, die gerade noch die
schnellsten von ihnen umkehren lässt.
```
Proposed:
```tex
Ihre größte kinetische
Energie $E_\mathrm{k,max}$ wird mit der Gegenspannung $V_\mathrm{s}$ (engl.
\engl{\textit{stopping potential}}, daher der Index s) gemessen. Das ist die bremsende Spannung, die gerade noch die
schnellsten von ihnen umkehren lässt.
```
Reason: the definition trails after "gemessen" as a dative apposition.

**F72** · Where: ch13_02.tex:394–397 · Severity: suggestion · Pattern: B
Now:
```tex
Nehmen wir
schwaches Licht von \SI{\val{s132-dim-I}}{\milli\watt\per\square\metre} und ein Quadrat von
\SI{\val{s132-dim-side}}{\nano\metre} Seitenlänge, etwa der Breite eines Atoms, beide Werte zur
Veranschaulichung gewählt.
```
Proposed:
```tex
Nehmen wir
als Beispiel schwaches Licht von \SI{\val{s132-dim-I}}{\milli\watt\per\square\metre} und ein Quadrat von
\SI{\val{s132-dim-side}}{\nano\metre} Seitenlänge, etwa der Breite eines Atoms.
```
Reason: the trailing "beide Werte zur Veranschaulichung gewählt" is an English afterthought (as Ch. 10, F60).

**F73** · Where: ch13_02.tex:402–403 · Severity: suggestion · Pattern: B
Now:
```tex
Jede
Portion, ein \term{Photon}, trägt die Energie
```
Proposed:
```tex
Jede
solche Portion heißt \term{Photon} und trägt die Energie
```
Reason: the defined term as an apposition between subject and verb.

**F74** · Where: ch13_02.tex:414–415 · Severity: should-fix · Pattern: B
Now:
```tex
$\Phi$ aufwenden, die kleinste Energie, die nötig ist, um ein Elektron aus dem Metall zu entfernen;
die schnellsten Elektronen verlassen es daher mit
```
Proposed:
```tex
$\Phi$ aufwenden. Das ist die kleinste Energie, die nötig ist, um ein Elektron aus dem Metall zu entfernen;
die schnellsten Elektronen verlassen es daher mit
```
Reason: the definition trails after the verb "aufwenden" as an apposition.

**F75** · Where: ch13_02.tex:424–425 · Severity: should-fix · Pattern: B
Now:
```tex
Durch die Elementarladung $e$ geteilt, sagt Gl.~\ref{eq-ch13-pho-einstein} eine Gerade voraus,
$V_\mathrm{s}=(h/e)\nu-\Phi/e$.
```
Proposed:
```tex
Teilen wir Gl.~\ref{eq-ch13-pho-einstein} durch die Elementarladung $e$, so sagt sie die Gerade
$V_\mathrm{s}=(h/e)\nu-\Phi/e$ voraus.
```
Reason: stil_de §3a: the formula stands after "voraus"; the fronted participle has no clear subject.

**F76** · Where: ch13_02.tex:427–428 · Severity: suggestion · Pattern: B
Now:
```tex
Robert Millikan prüfte dies 1916 an frisch geschnittenem Natrium im
Vakuum, beleuchtet mit den Linien einer Quecksilberdampflampe vom Grünen bis ins Ultraviolette.
```
Proposed:
```tex
Robert Millikan prüfte dies 1916: Er beleuchtete frisch geschnittenes Natrium im
Vakuum mit den Linien einer Quecksilberdampflampe vom Grünen bis ins Ultraviolette.
```
Reason: trailing participle; a relative clause would leave "das" between Natrium and Vakuum.

**F77** · Where: ch13_02.tex:450–451 · Severity: suggestion · Pattern: B
Now:
```tex
unter dem heutigen
exakten Wert, $\val{s132-h4}\times10^{-34}\ \mathrm{J\,s}$.
```
Proposed:
```tex
unter dem heutigen
exakten Wert von $\val{s132-h4}\times10^{-34}\ \mathrm{J\,s}$.
```
Reason: comma apposition of a value; "von" attaches it (as Ch. 10, F37).

**F78** · Where: ch13_02.tex:451–453 · Severity: suggestion · Pattern: B
Now:
```tex
Millikans eigenes Ergebnis,
$\val{s132-mil-hown}\times10^{-34}\ \mathrm{J\,s}$ in heutigen Einheiten, lag
\val{s132-mil-hownpct}\,\% zu tief,
```
Proposed:
```tex
Millikan selbst erhielt
$\val{s132-mil-hown}\times10^{-34}\ \mathrm{J\,s}$ (in heutigen Einheiten); das lag
\val{s132-mil-hownpct}\,\% zu tief,
```
Reason: a value apposition between subject and verb puts two numbers almost side by side.

**F79** · Where: ch13_02.tex:454–455 · Severity: suggestion · Pattern: B
Now:
```tex
Die Grenzfrequenz,
$\nu_0=\val{s132-nu0s-m}\times10^{\val{s132-nu0s-e}}\ \mathrm{s^{-1}}$, entspricht
```
Proposed:
```tex
Die Grenzfrequenz
$\nu_0=\val{s132-nu0s-m}\times10^{\val{s132-nu0s-e}}\ \mathrm{s^{-1}}$ entspricht
```
Reason: comma apposition of a formula at its noun (as Ch. 10, F43).

**F80** · Where: ch13_02.tex:466–468 · Severity: should-fix · Pattern: C
Now:
```tex
\step{Jetzt Sie} Wie groß ist die größte kinetische Energie, in Elektronenvolt, der Elektronen, die
die Quecksilberlinie bei \SI{\val{s132-hg254}}{\nano\metre} (Wellenlänge in Luft) aus Millikans
Natrium freisetzt?
```
Proposed:
```tex
\step{Jetzt Sie} Die Quecksilberlinie bei \SI{\val{s132-hg254}}{\nano\metre} (Wellenlänge in Luft) setzt
Elektronen aus Millikans Natrium frei. Wie groß ist die größte kinetische Energie dieser Elektronen
in Elektronenvolt?
```
Reason: "in Elektronenvolt" splits noun and genitive, then "die die" and a verb 20 words later.

**F81** · Where: ch13_02.tex:482–484 · Severity: suggestion · Pattern: B
Now:
```tex
Licht im nahen Infrarot bei
\SI{\val{s132-ir-lam}}{\nano\metre}, einer für dieses Beispiel gewählten Wellenlänge, liefert Photonen
von \SI{\val{s132-E-ir}}{\electronvolt}, deutlich weniger als die
```
Proposed:
```tex
Licht im nahen Infrarot bei der für dieses Beispiel gewählten Wellenlänge
\SI{\val{s132-ir-lam}}{\nano\metre} liefert Photonen
von \SI{\val{s132-E-ir}}{\electronvolt}, deutlich weniger als die
```
Reason: as F31.

**F82** · Where: ch13_02.tex:486–487 · Severity: suggestion · Pattern: A
Now:
```tex
weil kein einzelnes Photon genug Energie trägt, und
zwei Photonen legen ihre Energie nur in intensiven Laserpulsen auf einem Elektron zusammen.
```
Proposed:
```tex
weil kein einzelnes Photon genug Energie trägt.
Nur in intensiven Laserpulsen legen zwei Photonen ihre Energie auf einem Elektron zusammen.
```
Reason: the exception is a new statement; after "weil …, und" the reader expects a second reason.

**F83** · Where: ch13_02.tex:501–502 · Severity: suggestion · Pattern: B
Now:
```tex
Ein Strahl dieses Lichts mit
einer Leistung von \SI{\val{s132-P}}{\milli\watt}, einem von uns gewählten Wert, trägt
```
Proposed:
```tex
Ein Strahl dieses Lichts mit
einer von uns gewählten Leistung von \SI{\val{s132-P}}{\milli\watt} trägt
```
Reason: as F31.

**F84** · Where: ch13_02.tex:504–506 · Severity: should-fix · Pattern: B
Now:
```tex
so ist der Impuls, den sie pro Sekunde erhält, die Zahl der Photonen mal der Impuls jedes
einzelnen, eine Kraft von $\val{s132-F-m}\times10^{\val{s132-F-e}}\ \mathrm{N}$; sie ist gleich der
Leistung des Strahls geteilt durch $c$.
```
Proposed:
```tex
so ist der Impuls, den sie pro Sekunde erhält, gleich der Zahl der Photonen mal dem Impuls jedes
einzelnen. Das ist eine Kraft von $\val{s132-F-m}\times10^{\val{s132-F-e}}\ \mathrm{N}$; sie ist gleich der
Leistung des Strahls geteilt durch $c$.
```
Reason: "die Zahl … mal der Impuls …, eine Kraft von" stacks two predicates in apposition.

**F85** · Where: ch13_02.tex:521 · Severity: should-fix · Pattern: C
Now:
```tex
Jedes $2\pi$ steckt dann in der Größe, die es braucht,
```
Proposed:
```tex
Jedes $2\pi$ steckt dann in der Größe, in die es gehört,
```
Reason: in "die es braucht" either pronoun can be the subject (OS's rule); see "For OS" for the slight shift from "needs it".

### ch13_02_practice.tex

**F86** · Where: ch13_02_practice.tex:10–11 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Bestimmen Sie die mittlere Energie einer stehenden Welle dieser Frequenz,
Gl.~\ref{eq-ch13-pho-mean}, als Bruchteil von $k_\mathrm{B}T$,
```
Proposed:
```tex
(b) Bestimmen Sie mit Gl.~\ref{eq-ch13-pho-mean} die mittlere Energie einer stehenden Welle dieser
Frequenz als Bruchteil von $k_\mathrm{B}T$,
```
Reason: the equation reference in commas splits "Energie" from "als Bruchteil".

**F87** · Where: ch13_02_practice.tex:19–21 · Severity: suggestion · Pattern: B
Now:
```tex
Bei welcher Temperatur hat das Spektrum eines schwarzen Körpers, pro
Wellenlängeneinheit, sein Maximum bei der roten Helium-Neon-Laserlinie,
\SI{\val{s132-ne}}{\nano\metre} (Wellenlänge in Luft)?
```
Proposed:
```tex
Bei welcher Temperatur hat das Spektrum eines schwarzen Körpers pro
Wellenlängeneinheit sein Maximum bei der roten Helium-Neon-Laserlinie
(\SI{\val{s132-ne}}{\nano\metre}, Wellenlänge in Luft)?
```
Reason: two comma insertions and a trailing value in one question.

**F88** · Where: ch13_02_practice.tex:35–36 · Severity: suggestion · Pattern: B
Now:
```tex
Die mittlere Energie eines Oszillators,
Gl.~\ref{eq-ch13-pho-mean}, geteilt durch $k_\mathrm{B}T$ ist gleich
```
Proposed:
```tex
Die mittlere Energie eines Oszillators aus
Gl.~\ref{eq-ch13-pho-mean}, geteilt durch $k_\mathrm{B}T$, ist gleich
```
Reason: the comma pairs do not close; the reader cannot tell where the subject ends.

**F89** · Where: ch13_02_practice.tex:45 · Severity: suggestion · Pattern: D
Now:
```tex
Sie, dass ihre mittlere Energie durch Gl.~\ref{eq-ch13-pho-mean} gegeben ist und dass die
```
Proposed:
```tex
Sie, dass für ihre mittlere Energie Gl.~\ref{eq-ch13-pho-mean} gilt und dass die
```
Reason: "durch … gegeben" is a calque the role file names.

**F90** · Where: ch13_02_practice.tex:52–53 · Severity: suggestion · Pattern: B
Now:
```tex
bei der Temperatur der Sonnenoberfläche, \SI{\val{s132-Tsun}}{\kelvin}, die
Planck-Verteilung
```
Proposed:
```tex
bei der Temperatur der Sonnenoberfläche (\SI{\val{s132-Tsun}}{\kelvin}) die
Planck-Verteilung
```
Reason: the comma apposition puts the value next to the object "die Planck-Verteilung".

**F91** · Where: ch13_02_practice.tex:59–60 · Severity: suggestion · Pattern: B
Now:
```tex
(c) Rechnen Sie für
Beteigeuze, $T_\mathrm{eff}=\SI{\val{s132-Tbet}}{\kelvin}$, $\nu_\mathrm{max}$ in eine Wellenlänge um,
```
Proposed:
```tex
(c) Rechnen Sie $\nu_\mathrm{max}$ für
Beteigeuze ($T_\mathrm{eff}=\SI{\val{s132-Tbet}}{\kelvin}$) in eine Wellenlänge um,
```
Reason: two formulas side by side with only a comma between them (stil_de §3a).

### ch13_02_solutions.tex

**F92** · Where: ch13_02_solutions.tex:35–36 · Severity: suggestion · Pattern: B
Now:
```tex
Der Körper ist kühler als die Sonnenoberfläche,
\SI{\val{s132-Tsun}}{\kelvin}, im Einklang mit einem Maximum
```
Proposed:
```tex
Der Körper ist kühler als die Sonnenoberfläche
(\SI{\val{s132-Tsun}}{\kelvin}), im Einklang mit einem Maximum
```
Reason: comma apposition of a value.

**F93** · Where: ch13_02_solutions.tex:54–55 · Severity: suggestion · Pattern: B
Now:
```tex
jenseits der Grenzwellenlänge,
\SI{\val{s132-lam0}}{\nano\metre} (Beispiel~\ref{ex-ch13-pho-millikan}).
```
Proposed:
```tex
jenseits der Grenzwellenlänge von
\SI{\val{s132-lam0}}{\nano\metre} (Beispiel~\ref{ex-ch13-pho-millikan}).
```
Reason: as F77.

**F94** · Where: ch13_02_solutions.tex:58–60 · Severity: should-fix · Pattern: E
Now:
```tex
der Strahl sendet also pro Sekunde
seine Leistung geteilt durch die Energie eines Photons aus,
$(\val{s132-p5-P}\times10^{-3}\ \mathrm{J\,s^{-1}})$
```
Proposed:
```tex
die Zahl der Photonen, die der Strahl pro Sekunde
aussendet, ist also seine Leistung geteilt durch die Energie eines Photons,
$(\val{s132-p5-P}\times10^{-3}\ \mathrm{J\,s^{-1}})$
```
Reason: "sendet seine Leistung geteilt durch … aus" says the beam emits a quotient; the English ellipsis does not carry into German.

**F95** · Where: ch13_02_solutions.tex:84–86 · Severity: suggestion · Pattern: B
Now:
```tex
Die
Wahrscheinlichkeit für $n$ Stufen ist $q^n$ geteilt durch die Summe aller Gewichte,
$\sum_{n=0}^\infty q^n$ ${}=1/(1-q)$, die Summe der geometrischen Reihe.
```
Proposed:
```tex
Die
Wahrscheinlichkeit für $n$ Stufen ist $q^n$ geteilt durch die Summe aller Gewichte; nach der
geometrischen Reihe ist diese Summe $\sum_{n=0}^\infty q^n$ ${}=1/(1-q)$.
```
Reason: formula apposition followed by a second apposition that renames it.

**F96** · Where: ch13_02_solutions.tex:112–114 · Severity: suggestion · Pattern: C
Now:
```tex
Die Intervallhalbierung an
$f(x)=(\mathrm{e}^x-1)/x$ ${}-\val{s132-c2-r}$, das bei kleinem $x$ negativ und bei $x=1$ positiv ist,
ergibt $x=\val{s132-c2-x}$.
```
Proposed:
```tex
Die Funktion
$f(x)=(\mathrm{e}^x-1)/x$ ${}-\val{s132-c2-r}$ ist bei kleinem $x$ negativ und bei $x=1$ positiv;
die Intervallhalbierung ergibt $x=\val{s132-c2-x}$.
```
Reason: the neuter "das" has no neuter noun (it means f), and the clause splits subject and verb.

**F97** · Where: ch13_02_solutions.tex:134–135 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{\val{s132-c3-bet}}{\micro\metre}$, das \val{s132-c3-ratio}-Fache von $\lambda_\mathrm{max}$,
bei jeder Temperatur gleich dem Verhältnis $\val{s132-x5}/\val{s132-x3}$ der beiden Nullstellen.
```
Proposed:
```tex
${}=\SI{\val{s132-c3-bet}}{\micro\metre}$. Das ist das \val{s132-c3-ratio}-Fache von $\lambda_\mathrm{max}$;
bei jeder Temperatur ist dieser Faktor gleich dem Verhältnis $\val{s132-x5}/\val{s132-x3}$ der beiden Nullstellen.
```
Reason: two appositions trail after the result, the second without a noun to attach to.

**F98** · Where: ch13_02_solutions.tex:136–137 · Severity: suggestion · Pattern: B
Now:
```tex
welche Variable ihn auch
beschreibt, $\rho(\lambda,T)\,|\mathrm{d}\lambda|$
```
Proposed:
```tex
welche Variable ihn auch
beschreibt: $\rho(\lambda,T)\,|\mathrm{d}\lambda|$
```
Reason: the equation after the verb needs a colon to be read as the statement.

### ch13_03.tex

**F99** · Where: ch13_03.tex:5–6 · Severity: should-fix · Pattern: B
Now:
```tex
Atome senden scharfe Linien aus und absorbieren sie, jede ein Sprung zwischen zwei gebundenen
Energieniveaus;
```
Proposed:
```tex
Atome senden scharfe Linien aus und absorbieren sie; jede Linie ist ein Sprung zwischen zwei gebundenen
Energieniveaus.
```
Reason: "jede ein Sprung" is the English absolute "each a jump", without a verb.

**F100** · Where: ch13_03.tex:8–9 · Severity: suggestion · Pattern: C
Now:
```tex
\val{s133-nlines-W} Linien im Licht von leuchtendem Wasserstoffgas, verteilt vom Roten bis an den
Rand des Ultravioletten, gehorchen einer Formel
```
Proposed:
```tex
\val{s133-nlines-W} Linien im Licht von leuchtendem Wasserstoffgas verteilen sich vom Roten bis an den
Rand des Ultravioletten und gehorchen einer Formel
```
Reason: a participle insertion separates the subject from its verb.

**F101** · Where: ch13_03.tex:10–11 · Severity: suggestion · Pattern: B
Now:
```tex
davon ab, weniger als
$1/\val{s133-h-relinv}$ ihrer Wellenlänge.
```
Proposed:
```tex
davon ab; das ist weniger als
$1/\val{s133-h-relinv}$ ihrer Wellenlänge.
```
Reason: trailing value apposition after the verb particle.

**F102** · Where: ch13_03.tex:12–13 · Severity: suggestion · Pattern: A
Now:
```tex
(Abschnitt~\ref{sec-ch13-photons}), und kein
glattes Leuchten
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch13-photons}). Kein
glattes Leuchten
```
Reason: a general conclusion chained to a description with ", und".

**F103** · Where: ch13_03.tex:22–24 · Severity: suggestion · Pattern: C
Now:
```tex
Ihr
Licht, durch ein Prisma oder ein Gitter geschickt, fächert sich nicht zu einem Farbband auf, sondern
erscheint
```
Proposed:
```tex
Schicken
wir ihr Licht durch ein Prisma oder ein Gitter, so fächert es sich nicht zu einem Farbband auf, sondern
erscheint
```
Reason: participle insertion between subject and verb.

**F104** · Where: ch13_03.tex:26–28 · Severity: should-fix · Pattern: A
Now:
```tex
Diese Linien
stammen von neutralen Natriumatomen, und wie jede in diesem Abschnitt angegebene Wellenlänge einer
Linie sind sie in Luft gemessen,
```
Proposed:
```tex
Diese Linien
stammen von neutralen Natriumatomen. Ihre Wellenlängen sind, wie alle in diesem Abschnitt
angegebenen, in Luft gemessen,
```
Reason: ", und wie jede … einer Linie sind sie" chains a participle group of 9 words before the verb; "sie" can be atoms or lines.

**F105** · Where: ch13_03.tex:48–49 · Severity: suggestion · Pattern: E
Now:
```tex
In den Jahren \val{s133-fr-pres1} und \val{s133-fr-pres2}, als er die Brechung von Glas für
achromatische Fernrohre vermaß, berichtete Joseph von Fraunhofer der Bayerischen Akademie, dass das
```
Proposed:
```tex
Joseph von Fraunhofer vermaß die Brechung von Glas für achromatische Fernrohre und berichtete dabei
in den Jahren \val{s133-fr-pres1} und \val{s133-fr-pres2} der Bayerischen Akademie, dass das
```
Reason: the pronoun "er" comes before its name, in English order.

**F106** · Where: ch13_03.tex:60–61 · Severity: suggestion · Pattern: D
Now:
```tex
braucht man demnach nur die Stoffe, deren helle
Flammenlinien
```
Proposed:
```tex
muss man demnach nur die Stoffe finden, deren helle
Flammenlinien
```
Reason: "braucht man nur die Stoffe" renders "needs only the substances" and first reads as needing the substances themselves.

**F107** · Where: ch13_03.tex:91–93 · Severity: suggestion · Pattern: F
Now:
```tex
Was die Linien über die Atome selbst
aussagen, wird erst klar, wenn man ihre Wellenlängen miteinander vergleicht, und Wasserstoff bietet
den klarsten Fall.
```
Proposed:
```tex
Was die Linien über die Atome selbst
aussagen, zeigt sich erst, wenn man ihre Wellenlängen miteinander vergleicht; Wasserstoff bietet
den klarsten Fall.
```
Reason: "klar … klarsten" in one sentence.

**F108** · Where: ch13_03.tex:98–100 · Severity: should-fix · Pattern: C
Now:
```tex
Tabelle~\ref{tab-ch13-dis-balmer} führt die \val{s133-nlines-w} Linien auf, die
eine Standardtabelle der Atomspektren für Wasserstoff zwischen dem Roten und dem Rand des
Ultravioletten angibt.
```
Proposed:
```tex
Tabelle~\ref{tab-ch13-dis-balmer} führt die \val{s133-nlines-w} Linien des Wasserstoffs zwischen dem
Roten und dem Rand des Ultravioletten auf; sie stammen aus einer Standardtabelle der
Atomspektren.
```
Reason: "die eine Standardtabelle" first reads as "die eine" (the one); the verb comes 15 words later.

**F109** · Where: ch13_03.tex:112 · Severity: should-fix · Pattern: C
Now:
```tex
$n=3$, 4, 5, \dots{} die ganze Zahl, die die Linie kennzeichnet.
```
Proposed:
```tex
$n=3$, 4, 5, \dots{} die ganze Zahl, mit der die Linie gekennzeichnet ist.
```
Reason: "die die Linie": Zahl and Linie are both feminine singular; either can be the subject.

**F110** · Where: ch13_03.tex:113–114 · Severity: suggestion · Pattern: F
Now:
```tex
Hier passen
wir ihre eine anpassbare Konstante
```
Proposed:
```tex
Hier passen
wir ihre einzige Konstante
```
Reason: "passen … anpassbare … an"; "ihre eine" renders "its one".

**F111** · Where: ch13_03.tex:157–158 · Severity: suggestion · Pattern: E
Now:
```tex
Ihre Bedeutung zeigt die Formel am besten, wenn man ihren Kehrwert bildet. Die Wellenzahl einer Linie,
$\tilde\nu=1/\lambda$ (Gl.~\ref{eq-ch13-wav-wavenumber}), folgt aus
```
Proposed:
```tex
Am besten zeigt die Formel ihre Bedeutung, wenn man ihren Kehrwert bildet. Die Wellenzahl
$\tilde\nu=1/\lambda$ einer Linie (Gl.~\ref{eq-ch13-wav-wavenumber}) folgt aus
```
Reason: "Ihre" before its noun; the formula belongs at "Wellenzahl" (§3c).

**F112** · Where: ch13_03.tex:170–171 · Severity: suggestion · Pattern: B
Now:
```tex
Die Konstante davor, $4/\lambda_\infty=\val{s133-c4-m}\times10^{\val{s133-c4-e}}\ \mathrm{cm^{-1}}$,
ist die einzige angepasste Zahl der Formel.
```
Proposed:
```tex
Die vorangestellte Konstante $4/\lambda_\infty=\val{s133-c4-m}\times10^{\val{s133-c4-e}}\ \mathrm{cm^{-1}}$
ist die einzige angepasste Zahl der Formel.
```
Reason: comma apposition of a formula and value between subject and verb.

**F113** · Where: ch13_03.tex:172 · Severity: suggestion · Pattern: A
Now:
```tex
Vakuumwellenlängen denselben Wert, und diese Zahl ist eine Naturkonstante, die
```
Proposed:
```tex
Vakuumwellenlängen denselben Wert. Diese Zahl ist eine Naturkonstante, die
```
Reason: the precision remark and the physical meaning are two statements.

**F114** · Where: ch13_03.tex:178–180 · Severity: should-fix · Pattern: B
Now:
```tex
Die Terme lassen sich einmal auflisten,
$1/4=\val{s133-mn-t2}$, $1/9=\val{s133-mn-t3}$, $1/16=\val{s133-mn-t4}$, und jede Linie folgt durch
Subtraktion, $\val{s133-mn-t2}-\val{s133-mn-t3}=\val{s133-mn-d3}$ für $n=3$ und
```
Proposed:
```tex
Die Terme lassen sich einmal auflisten:
$1/4=\val{s133-mn-t2}$, $1/9=\val{s133-mn-t3}$, $1/16=\val{s133-mn-t4}$. Jede Linie folgt durch
Subtraktion: $\val{s133-mn-t2}-\val{s133-mn-t3}=\val{s133-mn-d3}$ für $n=3$ und
```
Reason: two lists of formulas trail after their verbs, joined by ", und".

**F115** · Where: ch13_03.tex:193 · Severity: suggestion · Pattern: B
Now:
```tex
dass seine Energie nur bestimmte Werte annehmen kann, seine \term{Energieniveaus}.
```
Proposed:
```tex
dass seine Energie nur bestimmte Werte annehmen kann: seine \term{Energieniveaus}.
```
Reason: the defined term trails after the verb; the colon marks it as the name.

**F116** · Where: ch13_03.tex:204–205 · Severity: suggestion · Pattern: F
Now:
```tex
Mit $hc$ multipliziert, macht die Formel aus Gl.~\ref{eq-ch13-dis-terms} aus jeder Linie des
Wasserstoffs eine Energiedifferenz,
```
Proposed:
```tex
Multiplizieren wir die Formel aus Gl.~\ref{eq-ch13-dis-terms} mit $hc$, so wird aus jeder Linie des
Wasserstoffs eine Energiedifferenz,
```
Reason: "aus Gl. … aus jeder Linie" with two meanings of "aus"; fronted participle.

**F117** · Where: ch13_03.tex:240–242 · Severity: should-fix · Pattern: B
Now:
```tex
Der Sprung vom Niveau 3, die rote Linie bei \SI{\val{s133-ha-nm1}}{\nano\metre}, setzt ein Photon von
$hc/\lambda=\val{s133-E-ha}$~eV frei, wie in Abschnitt~\ref{sec-ch00-units} in Elektronenvolt
umgerechnet.
```
Proposed:
```tex
Der Sprung vom Niveau 3 ergibt die rote Linie bei \SI{\val{s133-ha-nm1}}{\nano\metre} und setzt ein Photon von
$hc/\lambda=\val{s133-E-ha}$~eV frei (in Elektronenvolt umgerechnet wie in
Abschnitt~\ref{sec-ch00-units}).
```
Reason: "Der Sprung …, die rote Linie" puts a feminine apposition on a masculine noun; a participle tail follows.

**F118** · Where: ch13_03.tex:248 · Severity: suggestion · Pattern: C
Now:
```tex
Das Bild der Niveaus sagt auch Linien voraus, die die Serie nicht enthält.
```
Proposed:
```tex
Das Bild der Niveaus sagt auch Linien voraus, die in der Serie nicht vorkommen.
```
Reason: "die die" (OS, P3); only the verb's number shows which is the subject.

**F119** · Where: ch13_03.tex:250–252 · Severity: should-fix · Pattern: A
Now:
```tex
so ist auch die Differenz ihrer Wellenzahlen
wieder eine solche, und sie sollte die Wellenzahl eines Sprungs zwischen ihren oberen Niveaus sein,
vom Niveau 4 auf das Niveau 3.
```
Proposed:
```tex
so ist auch die Differenz ihrer Wellenzahlen
wieder eine solche. Sie sollte die Wellenzahl eines Sprungs zwischen ihren oberen Niveaus sein,
also vom Niveau 4 auf das Niveau 3.
```
Reason: after ", und" the "sie" can be the difference or a line; the example trails without a link.

**F120** · Where: ch13_03.tex:266 · Severity: suggestion · Pattern: D
Now:
```tex
Überschuss geht als kinetische Energie des freigesetzten Elektrons weg,
```
Proposed:
```tex
Überschuss wird zur kinetischen Energie des freigesetzten Elektrons,
```
Reason: "geht … weg" renders "goes off as".

**F121** · Where: ch13_03.tex:271–273 · Severity: should-fix · Pattern: B
Now:
```tex
Spektroskopiker geben
Niveauenergien als Wellenzahlen an, $E/(hc)$, und diese beiden liegen
\SI{\val{s133-na-p32}}{\per\centi\metre} und \SI{\val{s133-na-p12}}{\per\centi\metre} darüber.
```
Proposed:
```tex
Spektroskopiker geben
Niveauenergien als Wellenzahlen $E/(hc)$ an; die beiden oberen Niveaus liegen
\SI{\val{s133-na-p32}}{\per\centi\metre} und \SI{\val{s133-na-p12}}{\per\centi\metre} über dem tiefsten.
```
Reason: the formula trails after "an"; "diese beiden" and "darüber" point back across the sentence.

**F122** · Where: ch13_03.tex:277 · Severity: suggestion · Pattern: B
Now:
```tex
\val{s133-na-Esplit-eV}~eV, etwa $1/\val{s133-na-fracinv}$ jeder der beiden Photonenenergien.
```
Proposed:
```tex
\val{s133-na-Esplit-eV}~eV; das ist etwa $1/\val{s133-na-fracinv}$ jeder der beiden Photonenenergien.
```
Reason: a third value in apposition after two values joined by "oder".

**F123** · Where: ch13_03.tex:280–283 · Severity: should-fix · Pattern: B
Now:
```tex
Die Photonenenergien dieser Linien, einige Elektronenvolt, sind auf der Skala der thermischen Energie
groß. Bei \SI{\val{s133-Troom}}{\kelvin} beträgt $k_\mathrm{B}T$ nur \val{s133-kT-eV}~eV, ein kleiner
Bruchteil selbst der kleinsten Stufe aus Tabelle~\ref{tab-ch13-dis-balmer}, der \val{s133-E-ha}~eV
zwischen den Niveaus 2 und 3.
```
Proposed:
```tex
Mit einigen Elektronenvolt sind die Photonenenergien dieser Linien auf der Skala der thermischen Energie
groß. Bei \SI{\val{s133-Troom}}{\kelvin} beträgt $k_\mathrm{B}T$ nur \val{s133-kT-eV}~eV. Das ist ein kleiner
Bruchteil selbst der kleinsten Stufe aus Tabelle~\ref{tab-ch13-dis-balmer}, der \val{s133-E-ha}~eV
zwischen den Niveaus 2 und 3.
```
Reason: three appositions in two sentences; the second sentence chains two after its value.

**F124** · Where: ch13_03.tex:290–291 · Severity: suggestion · Pattern: C
Now:
```tex
und zwar über eine Zahl, die die klassische Physik ohne jede
anpassbare Konstante vorhersagt.
```
Proposed:
```tex
und zwar über eine Zahl, die sich in der klassischen Physik ohne jede
anpassbare Konstante vorhersagen lässt.
```
Reason: "die die klassische Physik": both feminine singular; either can be the subject.

**F125** · Where: ch13_03.tex:296–298 · Severity: suggestion · Pattern: B
Now:
```tex
Die
molare Wärmekapazität, die Steigung dieser Energie gegen die Temperatur
(Abschnitt~\ref{sec-ch02-heatcap}), beträgt dann
```
Proposed:
```tex
Die
molare Wärmekapazität ist die Steigung dieser Energie gegen die Temperatur
(Abschnitt~\ref{sec-ch02-heatcap}); sie beträgt dann
```
Reason: definition as an apposition between subject and verb.

**F126** · Where: ch13_03.tex:306–307 · Severity: suggestion · Pattern: E
Now:
```tex
Abbildung~\ref{fig-ch13-dis-solids} vergleicht drei Elemente mit dieser Regel, anhand gemessener
Wärmekapazitäten, geteilt durch $3R$.
```
Proposed:
```tex
Abbildung~\ref{fig-ch13-dis-solids} vergleicht die gemessenen Wärmekapazitäten dreier Elemente,
geteilt durch $3R$, mit dieser Regel.
```
Reason: what is compared trails after the comparison.

**F127** · Where: ch13_03.tex:337–339 · Severity: should-fix · Pattern: B
Now:
```tex
hängt
nicht von der Temperatur allein ab, sondern von der Größe ihrer Energiestufe, $h\nu$ für einen
Oszillator der Frequenz $\nu$ (Abschnitt~\ref{sec-ch13-photons}), im Vergleich zu $k_\mathrm{B}T$.
```
Proposed:
```tex
hängt
nicht von der Temperatur allein ab, sondern davon, wie groß ihre Energiestufe im Vergleich zu
$k_\mathrm{B}T$ ist; für einen Oszillator der Frequenz $\nu$ beträgt sie $h\nu$ (Abschnitt~\ref{sec-ch13-photons}).
```
Reason: the formula insertion separates "der Größe ihrer Energiestufe" from "im Vergleich zu $k_\mathrm{B}T$".

**F128** · Where: ch13_03.tex:365–367 · Severity: suggestion · Pattern: B
Now:
```tex
Es ist zweckmäßig, die Frequenz als Temperatur zu schreiben, die
\term{Einstein-Temperatur} $\Theta_\mathrm{E}=h\nu/k_\mathrm{B}$, sodass
$h\nu/(k_\mathrm{B}T)=\Theta_\mathrm{E}/T$ ist.
```
Proposed:
```tex
Es ist zweckmäßig, die Frequenz als Temperatur zu schreiben, als
\term{Einstein-Temperatur} $\Theta_\mathrm{E}=h\nu/k_\mathrm{B}$; dann ist
$h\nu/(k_\mathrm{B}T)=\Theta_\mathrm{E}/T$.
```
Reason: the defined term trails as a nominative apposition after an infinitive.

**F129** · Where: ch13_03.tex:384–385 · Severity: suggestion · Pattern: G
Now:
```tex
und die Division von
$\mathrm{e}^{\Theta_\mathrm{E}/T}$ durch ihn subtrahiert die Exponenten
```
Proposed:
```tex
und teilen wir
$\mathrm{e}^{\Theta_\mathrm{E}/T}$ durch ihn, so subtrahieren sich die Exponenten
```
Reason: nominal subject "die Division" doing the subtracting (stil_de §3a).

**F130** · Where: ch13_03.tex:408–410 · Severity: suggestion · Pattern: B
Now:
```tex
Das lässt für
Kupfer \val{s133-nfit-cu-w} Zeilen übrig, von \SI{\val{s133-T100}}{\kelvin} bis
\SI{\val{s133-cu-fithi}}{\kelvin}, und für Graphit \val{s133-nfit-gr} Zeilen.
```
Proposed:
```tex
Für
Kupfer bleiben damit \val{s133-nfit-cu-w} Zeilen von \SI{\val{s133-T100}}{\kelvin} bis
\SI{\val{s133-cu-fithi}}{\kelvin} übrig, für Graphit \val{s133-nfit-gr} Zeilen.
```
Reason: the range trails after "übrig" in commas.

**F131** · Where: ch13_03.tex:412–413 · Severity: suggestion · Pattern: G
Now:
```tex
Graphit, beide auf \SI{\val{s133-th-round}}{\kelvin} gerundet, weil das Weglassen einer einzigen
Zeile den Wert für Graphit um bis zu einige zehn Kelvin verschiebt.
```
Proposed:
```tex
Graphit. Beide Werte sind auf \SI{\val{s133-th-round}}{\kelvin} gerundet, weil sich der Wert für Graphit
um bis zu einige zehn Kelvin verschiebt, wenn wir eine einzige Zeile weglassen.
```
Reason: trailing participle and the nominal subject "das Weglassen".

**F132** · Where: ch13_03.tex:439–441 · Severity: should-fix · Pattern: C
Now:
```tex
Die drei Festkörper folgen in der Reihenfolge aufeinander, die die Überlegung aus
Abschnitt~\ref{sec-ch04-thirdlaw} vorhersagt, mit dem steifen Festkörper aus leichten Atomen ganz
unten, und das Modell versieht diese Überlegung nun mit Zahlen.
```
Proposed:
```tex
Die drei Festkörper folgen in der Reihenfolge aufeinander, die nach der Überlegung aus
Abschnitt~\ref{sec-ch04-thirdlaw} zu erwarten ist, mit dem steifen Festkörper aus leichten Atomen ganz
unten. Das Modell versieht diese Überlegung nun mit Zahlen.
```
Reason: "die die Überlegung": Reihenfolge and Überlegung are both feminine singular; then a ", und" chain.

**F133** · Where: ch13_03.tex:442 · Severity: suggestion · Pattern: B
Now:
```tex
beträgt die Stufe von Graphit, $h\nu=k_\mathrm{B}\Theta_\mathrm{E}$, das \val{s133-gr-xroom}-Fache von
```
Proposed:
```tex
beträgt die Stufe $h\nu=k_\mathrm{B}\Theta_\mathrm{E}$ von Graphit das \val{s133-gr-xroom}-Fache von
```
Reason: formula in commas between subject and predicate (§3c).

**F134** · Where: ch13_03.tex:453–456 · Severity: should-fix · Pattern: E
Now:
```tex
Gesucht ist mit der angepassten Einstein-Temperatur $\Theta_\mathrm{E}=\SI{\val{s133-th-gr}}{\kelvin}$
die Einsteinsche Wärmekapazität bei dieser Temperatur und ihr Vergleich mit dem gemessenen Wert.
Danach ist die Schwingungsfrequenz zu bestimmen, für die $\Theta_\mathrm{E}$ steht, als Frequenz und
als Wellenzahl, und anzugeben, wo Licht dieser Wellenzahl im Spektrum liegt.
```
Proposed:
```tex
Mit der angepassten Einstein-Temperatur $\Theta_\mathrm{E}=\SI{\val{s133-th-gr}}{\kelvin}$ ist
die Einsteinsche Wärmekapazität bei dieser Temperatur zu berechnen und mit dem gemessenen Wert zu vergleichen.
Danach ist die Schwingungsfrequenz, für die $\Theta_\mathrm{E}$ steht, als Frequenz und
als Wellenzahl zu bestimmen und anzugeben, wo Licht dieser Wellenzahl im Spektrum liegt.
```
Reason: "Gesucht ist mit …" inserts the given value before the subject (as Ch. 10, F20); "als Frequenz und als Wellenzahl" trails after the verb.

**F135** · Where: ch13_03.tex:493–494 · Severity: should-fix · Pattern: E
Now:
```tex
Das ist etwa das \val{s133-ex-lamratio}-Fache der
\SI{\val{s133-vis-hi}}{\nano\metre} am roten Ende des sichtbaren Bereichs, im Infraroten.
```
Proposed:
```tex
Diese Wellenlänge liegt im Infraroten, bei etwa dem \val{s133-ex-lamratio}-Fachen der
\SI{\val{s133-vis-hi}}{\nano\metre} am roten Ende des sichtbaren Bereichs.
```
Reason: the answer to the question asked ("wo … im Spektrum") hangs at the end without a verb.

**F136** · Where: ch13_03.tex:497–498 · Severity: should-fix · Pattern: C
Now:
```tex
und das Modell ersetzt diesen Bereich durch einen
typischen Wert, die einfachste Annahme, die die Quantenstufe noch enthält.
```
Proposed:
```tex
und das Modell ersetzt diesen Bereich durch einen
typischen Wert. Das ist die einfachste Annahme, in der die Quantenstufe noch enthalten ist.
```
Reason: trailing apposition, and in "die die Quantenstufe" both are feminine singular.

**F137** · Where: ch13_03.tex:524–525 · Severity: suggestion · Pattern: E
Now:
```tex
so wie es vom
Abstand seiner Niveaus abhängt, ob ein Atom eine bestimmte Wellenlänge aussendet.
```
Proposed:
```tex
so wie vom
Abstand der Niveaus eines Atoms abhängt, ob es eine bestimmte Wellenlänge aussendet.
```
Reason: "seiner" refers forward to "ein Atom".

### ch13_03_practice.tex

**F138** · Where: ch13_03_practice.tex:5 · Severity: suggestion · Pattern: D
Now:
```tex
jenseits derer aus Tabelle~\ref{tab-ch13-dis-balmer}.
```
Proposed:
```tex
jenseits der in Tabelle~\ref{tab-ch13-dis-balmer} aufgeführten.
```
Reason: "jenseits derer aus" renders "beyond those of".

**F139** · Where: ch13_03_practice.tex:13–15 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Um wie viel übertrifft jede die in Luft
gemessene Wellenlänge, \SI{\val{s133-na-d2}}{\nano\metre} und \SI{\val{s133-na-d1}}{\nano\metre}, in
Nanometern und in Prozent?
```
Proposed:
```tex
(b) Um wie viel übertreffen sie die in Luft
gemessenen Wellenlängen von \SI{\val{s133-na-d2}}{\nano\metre} und \SI{\val{s133-na-d1}}{\nano\metre}, in
Nanometern und in Prozent?
```
Reason: two values in apposition to a singular "Wellenlänge".

**F140** · Where: ch13_03_practice.tex:24–25 · Severity: suggestion · Pattern: B
Now:
```tex
Die rote Wasserstofflinie bei \SI{\val{s133-ha-nm1}}{\nano\metre},
der Sprung vom Niveau 3 auf das Niveau 2, trägt pro Photon \val{s133-E-ha}~eV.
```
Proposed:
```tex
Die rote Wasserstofflinie bei \SI{\val{s133-ha-nm1}}{\nano\metre}
gehört zum Sprung vom Niveau 3 auf das Niveau 2 und trägt pro Photon \val{s133-E-ha}~eV.
```
Reason: masculine apposition "der Sprung" on a feminine noun, between subject and verb.

**F141** · Where: ch13_03_practice.tex:32–34 · Severity: suggestion · Pattern: B
Now:
```tex
vergleichen Sie jede mit dem gemessenen
$C_{p,\mathrm{m}}$, \SI{\val{s133-p4-J200}}{\joule\per\kelvin\per\mole} und
\SI{\val{s133-p4-J500}}{\joule\per\kelvin\per\mole}.
```
Proposed:
```tex
vergleichen Sie jede mit dem gemessenen
$C_{p,\mathrm{m}}$ von \SI{\val{s133-p4-J200}}{\joule\per\kelvin\per\mole} beziehungsweise
\SI{\val{s133-p4-J500}}{\joule\per\kelvin\per\mole}.
```
Reason: comma apposition of two values to a symbol.

**F142** · Where: ch13_03_practice.tex:51–52 · Severity: suggestion · Pattern: B
Now:
```tex
die der Einstein-Temperatur
von Kupfer, $\Theta_\mathrm{E}=\SI{\val{s133-th-cu}}{\kelvin}$, entsprechen.
```
Proposed:
```tex
die der Einstein-Temperatur
$\Theta_\mathrm{E}=\SI{\val{s133-th-cu}}{\kelvin}$ von Kupfer entsprechen.
```
Reason: formula after the wrong noun ("Kupfer") in commas (§3c).

**F143** · Where: ch13_03_practice.tex:64–65 · Severity: suggestion · Pattern: B
Now:
```tex
Tabelle~\ref{tab-ch13-dis-balmer} gemessen, \SI{\val{s133-h3-meas}}{\nano\metre},
\SI{\val{s133-h4-meas}}{\nano\metre} und \SI{\val{s133-h5-meas}}{\nano\metre}, für $n=3$, 4 und 5.
```
Proposed:
```tex
Tabelle~\ref{tab-ch13-dis-balmer} gemessen: \SI{\val{s133-h3-meas}}{\nano\metre},
\SI{\val{s133-h4-meas}}{\nano\metre} und \SI{\val{s133-h5-meas}}{\nano\metre} für $n=3$, 4 und 5.
```
Reason: values trail after the participle; a colon marks the list.

**F144** · Where: ch13_03_practice.tex:74–76 · Severity: should-fix · Pattern: C
Now:
```tex
dass diese Differenz zu einem Sprung vom Niveau 4 auf das Niveau 3
gehört, einer Linie, die die Serie aus Tabelle~\ref{tab-ch13-dis-balmer} nicht enthält, und
vergleichen Sie sie mit dem Wert, den die angepasste Konstante ergibt.
```
Proposed:
```tex
dass diese Differenz zu einem Sprung vom Niveau 4 auf das Niveau 3
gehört, also zu einer Linie, die in der Serie aus Tabelle~\ref{tab-ch13-dis-balmer} nicht vorkommt.
Vergleichen Sie die Differenz mit dem Wert, den die angepasste Konstante ergibt.
```
Reason: "einer Linie, die die Serie": both feminine singular; the later "sie" can be the line, the series or the difference.

### ch13_03_solutions.tex

**F145** · Where: ch13_03_solutions.tex:7–8 · Severity: suggestion · Pattern: B
Now:
```tex
unterscheidet sich die
Wellenzahl von der der Grenze, $(4/\lambda_\infty)/2^2$, nur um den Term
```
Proposed:
```tex
unterscheidet sich die
Wellenzahl einer Linie von der Wellenzahl $(4/\lambda_\infty)/2^2$ der Grenze nur um den Term
```
Reason: "von der der Grenze" and a formula apposition in commas.

**F146** · Where: ch13_03_solutions.tex:25–27 · Severity: suggestion · Pattern: E
Now:
```tex
(b) Nach Gl.~\ref{eq-ch13-dis-levels} sendet ein Atom eine scharfe Linie nur
für Photonen aus oder absorbiert sie nur für Photonen, deren Energie $hc/\lambda$ gleich der
Differenz $\Delta E$ zweier seiner gebundenen Niveaus ist;
```
Proposed:
```tex
(b) Nach Gl.~\ref{eq-ch13-dis-levels} emittiert oder absorbiert ein Atom eine scharfe Linie nur
für Photonen, deren Energie $hc/\lambda$ gleich der
Differenz $\Delta E$ zweier seiner gebundenen Niveaus ist;
```
Reason: the separable "sendet … aus" forces "nur für Photonen" twice.

**F147** · Where: ch13_03_solutions.tex:32–33 · Severity: suggestion · Pattern: B
Now:
```tex
=\SI{\val{s133-p3-kJ}}{\kilo\joule\per\mole}$,
eine Stelle mehr, als die Daten rechtfertigen, beibehalten für das Verhältnis unten.
```
Proposed:
```tex
=\SI{\val{s133-p3-kJ}}{\kilo\joule\per\mole}$;
für das Verhältnis unten behalten wir eine Stelle mehr, als die Daten rechtfertigen.
```
Reason: verbless apposition with a trailing participle.

**F148** · Where: ch13_03_solutions.tex:60–61 · Severity: suggestion · Pattern: C
Now:
```tex
(b) $T=\Theta_\mathrm{E}/x$, mit der auf eine weitere Stelle behaltenen
Nullstelle \val{s133-p5-x3}, ergibt für Kupfer
```
Proposed:
```tex
(b) Mit der Nullstelle \val{s133-p5-x3}, auf eine weitere Stelle behalten,
ergibt $T=\Theta_\mathrm{E}/x$ für Kupfer
```
Reason: participle chain before "Nullstelle" between formula subject and verb.

**F149** · Where: ch13_03_solutions.tex:119–121 · Severity: suggestion · Pattern: B
Now:
```tex
=\SI{\val{s133-c2-pred6}}{\nano\metre}$,
\SI{\val{s133-c2-diff}}{\pico\metre} vom gemessenen Wert \SI{\val{s133-h6-meas}}{\nano\metre}
entfernt, in guter Übereinstimmung damit.
```
Proposed:
```tex
=\SI{\val{s133-c2-pred6}}{\nano\metre}$.
Das liegt \SI{\val{s133-c2-diff}}{\pico\metre} vom gemessenen Wert \SI{\val{s133-h6-meas}}{\nano\metre}
entfernt und stimmt gut mit ihm überein.
```
Reason: verbless chain of value, participle and "in guter Übereinstimmung damit".

### ch13_04.tex

**F150** · Where: ch13_04.tex:11–14 · Severity: should-fix · Pattern: B
Now:
```tex
Die gestreuten Elektronen bildeten einen starken
Strahl, der die Oberfläche unter \SI{\val{s134-dg-theta}}{\degree} gegen ihre Normale verließ, die
Linie, entlang der der Strahl eingefallen war, so wie Röntgenstrahlen scharfe Strahlen bilden, wenn
ein Kristall sie streut.
```
Proposed:
```tex
Die gestreuten Elektronen bildeten einen starken
Strahl, der die Oberfläche unter \SI{\val{s134-dg-theta}}{\degree} gegen ihre Normale verließ; entlang
dieser Normalen war der Strahl eingefallen. Ebenso bilden Röntgenstrahlen scharfe Strahlen, wenn
ein Kristall sie streut.
```
Reason: ", die Linie, entlang der der" trails after a relative clause, then a "so wie" comparison hangs on it.

**F151** · Where: ch13_04.tex:18–19 · Severity: suggestion · Pattern: A
Now:
```tex
kommt in Portionen an (Abschnitt~\ref{sec-ch13-photons}), und
die Elektronen in den \engl{Bell Laboratories} zeigten das Umgekehrte:
```
Proposed:
```tex
kommt in Portionen an (Abschnitt~\ref{sec-ch13-photons}).
Die Elektronen in den \engl{Bell Laboratories} zeigten das Umgekehrte:
```
Reason: the contrast reads better as two sentences.

**F152** · Where: ch13_04.tex:20–22 · Severity: should-fix · Pattern: A
Now:
```tex
Diese Wellenlänge erscheint auch, wenn
Elektronen einzeln Doppelspalt-Interferenzstreifen aufbauen, und dieselbe Beziehung erklärt, warum
ein Baseball oder irgendetwas anderes, das wir in der Hand halten können, sie nie zeigt.
```
Proposed:
```tex
Diese Wellenlänge erscheint auch, wenn
Elektronen einzeln Doppelspalt-Interferenzstreifen aufbauen. Dieselbe Beziehung erklärt, warum
ein Baseball oder irgendetwas anderes, das wir in der Hand halten können, seine Wellenlänge nie zeigt.
```
Reason: the final "sie" is 25 words from "Wellenlänge"; "Beziehung" is nearer and also feminine.

**F153** · Where: ch13_04.tex:43–44 · Severity: suggestion · Pattern: A
Now:
```tex
De Broglies Doktorarbeit wurde 1925 gedruckt, vor den weiter unten beschriebenen Versuchen, und er
erhielt den Nobelpreis für Physik 1929
```
Proposed:
```tex
De Broglies Doktorarbeit wurde 1925 gedruckt, noch vor den weiter unten beschriebenen Versuchen. Er
erhielt den Nobelpreis für Physik 1929
```
Reason: trailing time phrase, then a new subject after ", und er".

**F154** · Where: ch13_04.tex:49 · Severity: suggestion · Pattern: C
Now:
```tex
der Potentialdifferenz, die es beschleunigt.
```
Proposed:
```tex
der Potentialdifferenz, von der es beschleunigt wird.
```
Reason: in "die es beschleunigt" either pronoun can be the subject (OS's rule).

**F155** · Where: ch13_04.tex:51–53 · Severity: suggestion · Pattern: B
Now:
```tex
Seine
kinetische Energie ist auch $E_\mathrm{k}=\frac{1}{2}m_\mathrm{e}v^2$, mit der Masse $m_\mathrm{e}$ des
Elektrons, und mit $v=p/m_\mathrm{e}$ wird daraus
```
Proposed:
```tex
Seine
kinetische Energie ist auch $E_\mathrm{k}=\frac{1}{2}m_\mathrm{e}v^2$, wobei $m_\mathrm{e}$ die Masse des
Elektrons ist; mit $v=p/m_\mathrm{e}$ wird daraus
```
Reason: "mit der Masse …, und mit $v=$" uses "mit" twice in different senses.

**F156** · Where: ch13_04.tex:63–64 · Severity: suggestion · Pattern: C
Now:
```tex
Die Gleichung verwendet die kinetische Energie der klassischen Mechanik,
die gilt, solange
```
Proposed:
```tex
Die Gleichung verwendet die klassische kinetische Energie.
Diese gilt, solange
```
Reason: "die gilt" can point to Energie or Mechanik; with "klassische kinetische Energie" only one noun remains.

**F157** · Where: ch13_04.tex:66–67 · Severity: suggestion · Pattern: B
Now:
```tex
$\val{s134-v54-m}\times10^{\val{s134-v54-e}}\ \mathrm{m\,s^{-1}}$, \val{s134-v54-pc}\,\% der
Lichtgeschwindigkeit.
```
Proposed:
```tex
$\val{s134-v54-m}\times10^{\val{s134-v54-e}}\ \mathrm{m\,s^{-1}}$, also mit \val{s134-v54-pc}\,\% der
Lichtgeschwindigkeit.
```
Reason: two values side by side with only a comma (stil_de §3a).

**F158** · Where: ch13_04.tex:71–72 · Severity: suggestion · Pattern: F
Now:
```tex
Quadrieren von Gl.~\ref{eq-ch13-mat-electron} ergibt $\lambda^2=(h^2/(2m_\mathrm{e}e))/V$, und die
Konstanten in der Klammer ergeben zusammen
```
Proposed:
```tex
Quadrieren wir Gl.~\ref{eq-ch13-mat-electron}, so erhalten wir $\lambda^2=(h^2/(2m_\mathrm{e}e))/V$; die
Konstanten in der Klammer ergeben zusammen
```
Reason: "ergibt … ergeben" in one sentence, with a nominal subject.

**F159** · Where: ch13_04.tex:110–111 · Severity: should-fix · Pattern: B
Now:
```tex
aber seine Wellenlänge beträgt nur \SI{\val{s134-pr-pm}}{\pico\metre}, kürzer um die
Quadratwurzel des Massenverhältnisses, einen Faktor \val{s134-pr-fac}.
```
Proposed:
```tex
aber seine Wellenlänge beträgt nur \SI{\val{s134-pr-pm}}{\pico\metre}. Sie ist um die
Quadratwurzel des Massenverhältnisses kürzer, also um den Faktor \val{s134-pr-fac}.
```
Reason: two trailing appositions after the value, the second in the accusative without a governing word.

**F160** · Where: ch13_04.tex:118–120 · Severity: should-fix · Pattern: B
Now:
```tex
Der Strahl im Versuch von Davisson und Germer traf senkrecht, entlang ihrer Normalen, auf die
Kristalloberfläche, und die Oberfläche wirkte als Gitter, eine regelmäßige Anordnung von Linien, die
eine Welle in scharfe Strahlen streut.
```
Proposed:
```tex
Der Strahl im Versuch von Davisson und Germer traf senkrecht auf die Kristalloberfläche, entlang
ihrer Normalen. Die Oberfläche wirkte als Gitter, also als regelmäßige Anordnung von Linien, an der
eine Welle in scharfe Strahlen gestreut wird.
```
Reason: "ihrer" comes before its noun; nominative apposition after "als Gitter"; "die eine Welle" first reads as "die eine".

**F161** · Where: ch13_04.tex:139–140 · Severity: suggestion · Pattern: B
Now:
```tex
längeren Weg zurück (dick), die Seite gegenüber $\theta$
  im schattierten rechtwinkligen Dreieck.
```
Proposed:
```tex
längeren Weg zurück (dick; die Seite gegenüber $\theta$
  im schattierten rechtwinkligen Dreieck).
```
Reason: the apposition after the verb particle names the extra path, not the subject.

**F162** · Where: ch13_04.tex:161–164 · Severity: should-fix · Pattern: C
Now:
```tex
Gleichung~\ref{eq-ch13-mat-grating} ist allerdings nicht
die Bragg-Gleichung der Röntgenkristallographie, $n\lambda=2d\sin\theta_\mathrm{B}$, die ihren Winkel
$\theta_\mathrm{B}$ gegen Atomebenen im Inneren des Kristalls misst und nicht gegen die Normale der
Kristalloberfläche.
```
Proposed:
```tex
Gleichung~\ref{eq-ch13-mat-grating} ist allerdings nicht
die Bragg-Gleichung $n\lambda=2d\sin\theta_\mathrm{B}$ der Röntgenkristallographie. In der Bragg-Gleichung ist der Winkel
$\theta_\mathrm{B}$ gegen Atomebenen im Inneren des Kristalls gemessen und nicht gegen die Normale der
Kristalloberfläche.
```
Reason: after the formula, "die" can point to Bragg-Gleichung or Röntgenkristallographie.

**F163** · Where: ch13_04.tex:174–175 · Severity: suggestion · Pattern: B
Now:
```tex
längeren Weg zurück (dick), jeweils die Seite gegenüber
  $\theta_\mathrm{B}$ in einem schattierten rechtwinkligen Dreieck mit der Hypotenuse $d$.
```
Proposed:
```tex
längeren Weg zurück (dick; jeweils die Seite gegenüber
  $\theta_\mathrm{B}$ in einem schattierten rechtwinkligen Dreieck mit der Hypotenuse $d$).
```
Reason: as F161.

**F164** · Where: ch13_04.tex:188–193 · Severity: should-fix · Pattern: B
Now:
```tex
Die reflektierten Wellen verstärken sich, wenn dieser Gangunterschied,
$2d\sin\theta_\mathrm{B}$, eine ganze Zahl von Wellenlängen beträgt,
\[
  n\lambda=2d\sin\theta_\mathrm{B};
\]
das ist die \term{Bragg-Gleichung}, mit der Ordnung $n=1,2,\ldots$.
```
Proposed:
```tex
Die reflektierten Wellen verstärken sich, wenn dieser Gangunterschied
$2d\sin\theta_\mathrm{B}$ eine ganze Zahl von Wellenlängen beträgt,
\[
  n\lambda=2d\sin\theta_\mathrm{B};
\]
das ist die \term{Bragg-Gleichung}; die Ordnung ist $n=1,2,\ldots$.
```
Reason: ", mit der Ordnung" first reads as a relative clause ("mit der …"); comma apposition of the formula.

**F165** · Where: ch13_04.tex:203–204 · Severity: suggestion · Pattern: D
Now:
```tex
und die Methode erreichte später die
Moleküle des Lebens.
```
Proposed:
```tex
und später wurde die Methode auch auf die
Moleküle des Lebens angewandt.
```
Reason: "erreichte die Moleküle des Lebens" renders "reached the molecules of life".

**F166** · Where: ch13_04.tex:224–225 · Severity: suggestion · Pattern: G
Now:
```tex
Gesucht ist der Vergleich der Wellenlänge, die der
Kristall angibt, mit der De-Broglie-Wellenlänge der Elektronen.
```
Proposed:
```tex
Die Wellenlänge, die der
Kristall angibt, ist mit der De-Broglie-Wellenlänge der Elektronen zu vergleichen.
```
Reason: nominal "der Vergleich … mit" with a relative clause between its two parts.

**F167** · Where: ch13_04.tex:249–250 · Severity: suggestion · Pattern: B
Now:
```tex
Die Wellenlänge aus dem Kristall,
\SI{\val{s134-ex-lc}}{\nano\metre}, stimmt gut
```
Proposed:
```tex
Die Wellenlänge
\SI{\val{s134-ex-lc}}{\nano\metre} aus dem Kristall stimmt gut
```
Reason: comma apposition of a value between subject and verb.

**F168** · Where: ch13_04.tex:254–255 · Severity: suggestion · Pattern: D
Now:
```tex
einen Strahl, aus dem der
Kristall eine Wellenlänge von \SI{\val{s134-yt-lc}}{\nano\metre} angibt.
```
Proposed:
```tex
einen Strahl, für den der
Kristall eine Wellenlänge von \SI{\val{s134-yt-lc}}{\nano\metre} ergibt.
```
Reason: "aus dem der Kristall … angibt" mixes the beam as source with the crystal as speaker.

**F169** · Where: ch13_04.tex:261–262 · Severity: suggestion · Pattern: E
Now:
```tex
Ringe
statt einzelner Strahlen ergibt die Beugung, wenn
```
Proposed:
```tex
Die Beugung
ergibt Ringe statt einzelner Strahlen, wenn
```
Reason: the plural object first with a singular verb makes the reader look for the subject.

**F170** · Where: ch13_04.tex:270–272 · Severity: suggestion · Pattern: B
Now:
```tex
jedes ihrer
Photonen trägt also die Energie $hc/\lambda$, \val{s134-xr-ph}~\si{\electronvolt}. Ein Elektron mit
derselben Wellenlänge hat denselben Impuls, $h/\lambda$, aber
```
Proposed:
```tex
jedes ihrer
Photonen trägt also die Energie $hc/\lambda$ von \val{s134-xr-ph}~\si{\electronvolt}. Ein Elektron mit
derselben Wellenlänge hat denselben Impuls $h/\lambda$, aber
```
Reason: formula and value side by side with only a comma (stil_de §3a); comma apposition at "Impuls".

**F171** · Where: ch13_04.tex:286–287 · Severity: suggestion · Pattern: C
Now:
```tex
und ein Detektor weit hinter der Wand zeichnet auf, wo sie
ankommt.
```
Proposed:
```tex
und ein Detektor weit hinter der Wand zeichnet auf, wo die Welle
ankommt.
```
Reason: "sie" can point to Wand or Welle.

**F172** · Where: ch13_04.tex:288–289 · Severity: suggestion · Pattern: B
Now:
```tex
und der Detektor zeichnet helle und dunkle Streifen auf,
die \opchemterm{Interferenzstreifen}\index{Interferenzstreifen}; die hellen
```
Proposed:
```tex
und der Detektor zeichnet helle und dunkle
\opchemterm{Interferenzstreifen}\index{Interferenzstreifen} auf; die hellen
```
Reason: the term trails after the verb particle as an apposition.

**F173** · Where: ch13_04.tex:293–295 · Severity: should-fix · Pattern: B
Now:
```tex
(Abschnitt~\ref{sec-ch00-estimates}), mit dem relativen Fehler
$\theta^2/6$, der nahe den ersten Streifen, bei etwa $10^{\val{s134-mn2-e}}\ \mathrm{rad}$, nur
$\val{s134-mn2-rel-m}\times10^{\val{s134-mn2-rel-e}}$ beträgt.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch00-estimates}). Der relative Fehler
$\theta^2/6$ beträgt nahe den ersten Streifen (bei etwa $10^{\val{s134-mn2-e}}\ \mathrm{rad}$) nur
$\val{s134-mn2-rel-m}\times10^{\val{s134-mn2-rel-e}}$.
```
Reason: the main number sits in a relative clause with a value insertion before its verb.

**F174** · Where: ch13_04.tex:316–317 · Severity: suggestion · Pattern: B
Now:
```tex
Spalte im Abstand von \SI{\val{s134-ds-dmm}}{\milli\metre}, leicht herzustellen, würden
die Streifen \val{s134-ds-mmfac}-mal so eng zusammendrängen, auf
```
Proposed:
```tex
Leicht herzustellende Spalte im Abstand von \SI{\val{s134-ds-dmm}}{\milli\metre} würden
die Streifen \val{s134-ds-mmfac}-mal so eng zusammendrängen, nämlich auf
```
Reason: the inserted "leicht herzustellen" renders the English "easy to make"; "auf" then trails without a link.

**F175** · Where: ch13_04.tex:328–330 · Severity: should-fix · Pattern: C
Now:
```tex
Nach \val{s134-f1-n4}, etwa so vielen, wie in \val{s134-ds-hours-w} Stunden zusammenkommen,
wenn \val{s134-ds-rate-w} Elektron pro Sekunde eintrifft, sind sie scharf und liegen nahe
\SI{\val{s134-ds-dth}}{\micro\radian} auseinander.
```
Proposed:
```tex
Nach \val{s134-f1-n4} sind sie scharf und liegen nahe
\SI{\val{s134-ds-dth}}{\micro\radian} auseinander; so viele Elektronen kommen etwa in \val{s134-ds-hours-w} Stunden
zusammen, wenn \val{s134-ds-rate-w} Elektron pro Sekunde eintrifft.
```
Reason: an apposition with two subordinate clauses (14 words) before the verb; word values stay in the nominative and accusative, as the file's note requires.

**F176** · Where: ch13_04.tex:330–331 · Severity: suggestion · Pattern: B
Now:
```tex
weil jeder
Spalt, \SI{\val{s134-ds-w}}{\nano\metre} breit, für sich allein beugt
```
Proposed:
```tex
weil jeder der
\SI{\val{s134-ds-w}}{\nano\metre} breiten Spalte für sich allein beugt
```
Reason: comma insertion of the width between subject and verb.

**F177** · Where: ch13_04.tex:342–343 · Severity: suggestion · Pattern: B
Now:
```tex
zufällig aus dem idealen Doppelspaltmuster gezogen, den Streifen der beiden Spalte unter der
  Einhüllenden eines Einzelspalts.
```
Proposed:
```tex
zufällig aus dem idealen Doppelspaltmuster gezogen, also aus den Streifen der beiden Spalte unter der
  Einhüllenden eines Einzelspalts.
```
Reason: the dative apposition has no preposition to govern it.

**F178** · Where: ch13_04.tex:362–364 · Severity: suggestion · Pattern: C
Now:
```tex
und legt die
\SI{\val{s134-ds-L}}{\centi\metre} vom schmalen Spalt, der den Strahl formt, bis zum Doppelspalt in
etwa \SI{\val{s134-ds-tf}}{\nano\second} zurück.
```
Proposed:
```tex
und braucht für die
\SI{\val{s134-ds-L}}{\centi\metre} vom schmalen Spalt, der den Strahl formt, bis zum Doppelspalt
etwa \SI{\val{s134-ds-tf}}{\nano\second}.
```
Reason: "legt … zurück" brackets a relative clause and two values.

**F179** · Where: ch13_04.tex:375 · Severity: suggestion · Pattern: D
Now:
```tex
Die Apparatur von 2013 trug außerdem eine bewegliche Blende,
```
Proposed:
```tex
Die Apparatur von 2013 hatte außerdem eine bewegliche Blende,
```
Reason: "trug" renders "carried".

**F180** · Where: ch13_04.tex:376–378 · Severity: suggestion · Pattern: E
Now:
```tex
Den
Vergleich, berechnet für dieselben Parameter und dieselbe Laufzeit, zeigt
Abbildung~\ref{fig-ch13-mat-slits}.
```
Proposed:
```tex
Abbildung~\ref{fig-ch13-mat-slits}
zeigt diesen Vergleich, berechnet für dieselben Parameter und dieselbe
Laufzeit.
```
Reason: object first with a participle insertion; the subject comes last.

**F181** · Where: ch13_04.tex:384 · Severity: suggestion · Pattern: G
Now:
```tex
Stattdessen entfernt sein Öffnen Ereignisse unter diesen Winkeln.
```
Proposed:
```tex
Stattdessen fallen unter diesen Winkeln Ereignisse weg, wenn wir ihn öffnen.
```
Reason: the nominalized "sein Öffnen" as the agent.

**F182** · Where: ch13_04.tex:414–416 · Severity: should-fix · Pattern: A
Now:
```tex
Es kann auch
einen Gegenstand meinen, der einen bestimmten Weg nimmt, durch den einen Spalt oder den anderen, und
der Versuch lässt diese zweite Bedeutung neben den Streifen nicht zu.
```
Proposed:
```tex
Es kann auch
einen Gegenstand meinen, der einen bestimmten Weg nimmt, durch den einen Spalt oder den anderen.
Diese zweite Bedeutung lässt der Versuch neben den Streifen nicht zu.
```
Reason: after "der … nimmt, …, und der" the reader takes the second "der" as a second relative pronoun.

**F183** · Where: ch13_04.tex:424–425 · Severity: suggestion · Pattern: A
Now:
```tex
so, als wäre nur dieser Spalt offen, und ihr Muster ist die Summe zweier
Einzelspaltmuster.
```
Proposed:
```tex
so, als wäre nur dieser Spalt offen. Ihr Muster ist die Summe zweier
Einzelspaltmuster.
```
Reason: a 40-word sentence; the consequence is a statement of its own.

**F184** · Where: ch13_04.tex:430–432 · Severity: suggestion · Pattern: E
Now:
```tex
Die Theorie macht aus dieser statistischen Lesart der Punkte, bei der die
Welle nur die Wahrscheinlichkeit jedes Landeorts angibt, in Abschnitt~\ref{sec-ch14-born} eine
allgemeine Regel.
```
Proposed:
```tex
In Abschnitt~\ref{sec-ch14-born} macht die Theorie aus dieser statistischen Lesart der Punkte, bei der die
Welle nur die Wahrscheinlichkeit jedes Landeorts angibt, eine
allgemeine Regel.
```
Reason: the section reference between the relative clause and the object lengthens the bracket "macht … eine Regel".

**F185** · Where: ch13_04.tex:437–439 · Severity: should-fix · Pattern: B
Now:
```tex
Mit
\SI{\val{s134-bb-v}}{\metre\per\second} geworfen, einer zur Veranschaulichung gewählten
Geschwindigkeit, hat der Ball den Impuls
```
Proposed:
```tex
Mit einer zur
Veranschaulichung gewählten Geschwindigkeit von \SI{\val{s134-bb-v}}{\metre\per\second} geworfen,
hat der Ball den Impuls
```
Reason: a dative apposition after the participle has no noun to attach to.

**F186** · Where: ch13_04.tex:450–454 · Severity: should-fix · Pattern: B
Now:
```tex
Nach
Gl.~\ref{eq-ch13-mat-fringe} bräuchten Streifen, die so weit auseinanderliegen wie die der
Elektronen, \SI{\val{s134-ds-dth}}{\micro\radian}, Öffnungen im Abstand von etwa
$10^{\val{s134-bb-dneed-e}}\ \mathrm{m}$, viel enger, als sich irgendeine Wand schneiden lässt, und
viel zu eng, als dass ein Ball hindurchpasste.
```
Proposed:
```tex
Damit Streifen so weit
auseinanderliegen wie die der Elektronen (\SI{\val{s134-ds-dth}}{\micro\radian}), bräuchte man nach
Gl.~\ref{eq-ch13-mat-fringe} Öffnungen im Abstand von etwa
$10^{\val{s134-bb-dneed-e}}\ \mathrm{m}$. Das ist viel enger, als sich irgendeine Wand schneiden lässt, und
viel zu eng, als dass ein Ball hindurchpasste.
```
Reason: "Streifen … bräuchten Öffnungen": a value apposition sits between subject and object, and two comparisons trail.

**F187** · Where: ch13_04.tex:454–455 · Severity: suggestion · Pattern: F
Now:
```tex
Durch eine einzelne Öffnung der Breite
$w=\SI{\val{s134-bb-slit}}{\metre}$, eine zur Veranschaulichung gewählte Breite, würde
```
Proposed:
```tex
Durch eine einzelne Öffnung der zur Veranschaulichung gewählten Breite
$w=\SI{\val{s134-bb-slit}}{\metre}$ würde
```
Reason: "Breite … Breite"; the apposition is nominative after a genitive.

**F188** · Where: ch13_04.tex:462–463 · Severity: suggestion · Pattern: B
Now:
```tex
Ein Elektron, das auf die Geschwindigkeit des Balls, \SI{\val{s134-bb-v}}{\metre\per\second},
abgebremst ist,
```
Proposed:
```tex
Ein Elektron, das auf die Geschwindigkeit des Balls (\SI{\val{s134-bb-v}}{\metre\per\second})
abgebremst ist,
```
Reason: comma apposition of a value inside a relative clause.

### ch13_04_practice.tex

**F189** · Where: ch13_04_practice.tex:9–10 · Severity: should-fix · Pattern: B
Now:
```tex
damit seine Wellenlänge gleich der
Länge der C-C-Bindung in Ethan ist, \SI{\val{s134-p1-cc}}{\pico\metre}?}
```
Proposed:
```tex
damit seine Wellenlänge gleich der
Länge der C-C-Bindung in Ethan (\SI{\val{s134-p1-cc}}{\pico\metre}) ist?}
```
Reason: OS's P4: the value trails after the verb instead of standing at its noun.

**F190** · Where: ch13_04_practice.tex:21–22 · Severity: suggestion · Pattern: B
Now:
```tex
Elektronen von \SI{\val{s134-ds-E}}{\electronvolt}, mit
$\lambda=\SI{\val{s134-ds-lam}}{\pico\metre}$, zwei Spalte
```
Proposed:
```tex
Elektronen von \SI{\val{s134-ds-E}}{\electronvolt}
($\lambda=\SI{\val{s134-ds-lam}}{\pico\metre}$) zwei Spalte
```
Reason: the comma insertion "mit λ = …" separates subject and object of "passierten".

**F191** · Where: ch13_04_practice.tex:27–30 · Severity: should-fix · Pattern: C
Now:
```tex
Der Bohrsche Radius, $a_0=\SI{\val{s134-p5-a0}}{\pico\metre}$, ist eine
natürliche Längeneinheit für Atome. Berechnen Sie die Geschwindigkeit und die kinetische Energie, in
Elektronenvolt, eines Elektrons, dessen De-Broglie-Wellenlänge gleich $a_0$ ist, und geben Sie an, ob
Gl.~\ref{eq-ch13-mat-electron}, die die klassische kinetische Energie verwendet, dafür ausreicht.
```
Proposed:
```tex
Der Bohrsche Radius $a_0=\SI{\val{s134-p5-a0}}{\pico\metre}$ ist eine
natürliche Längeneinheit für Atome. Berechnen Sie für ein Elektron, dessen De-Broglie-Wellenlänge gleich
$a_0$ ist, die Geschwindigkeit und die kinetische Energie in Elektronenvolt, und geben Sie an, ob
Gl.~\ref{eq-ch13-mat-electron} mit ihrer klassischen kinetischen Energie dafür ausreicht.
```
Reason: "in Elektronenvolt" splits noun and genitive; "die die klassische kinetische Energie": both feminine singular.

**F192** · Where: ch13_04_practice.tex:34–35 · Severity: suggestion · Pattern: B
Now:
```tex
(c) Wie lange, in Jahren, bräuchte der Ball bei dieser
Geschwindigkeit,
```
Proposed:
```tex
(c) Wie viele Jahre bräuchte der Ball bei dieser
Geschwindigkeit,
```
Reason: the unit as an insertion renders "How long, in years,".

**F193** · Where: ch13_04_practice.tex:41–42 · Severity: suggestion · Pattern: B
Now:
```tex
Vergleichen Sie jede mit der C-C-Bindung von Ethan,
\SI{\val{s134-c1-cc}}{\pico\metre}, und geben
```
Proposed:
```tex
Vergleichen Sie jede mit der C-C-Bindung von Ethan
(\SI{\val{s134-c1-cc}}{\pico\metre}), und geben
```
Reason: comma apposition of a value after the wrong noun ("Ethan").

**F194** · Where: ch13_04_practice.tex:54–55 · Severity: suggestion · Pattern: B
Now:
```tex
(a) Wie viele helle Doppelspaltstreifen, an den Lagen nach Gl.~\ref{eq-ch13-mat-grating}, liegen
innerhalb dieses zentralen Maximums?
```
Proposed:
```tex
(a) Wie viele helle Doppelspaltstreifen (an den Lagen nach Gl.~\ref{eq-ch13-mat-grating}) liegen
innerhalb dieses zentralen Maximums?
```
Reason: comma insertion between subject and verb of the question.

### ch13_04_solutions.tex

**F195** · Where: ch13_04_solutions.tex:5–6 · Severity: suggestion · Pattern: A
Now:
```tex
es hängt also von beiden
Spalten ab, und an den dunklen Streifen
```
Proposed:
```tex
es hängt also von beiden
Spalten ab. An den dunklen Streifen
```
Reason: three statements in one ", und" chain.

**F196** · Where: ch13_04_solutions.tex:69–70 · Severity: suggestion · Pattern: E
Now:
```tex
halbiert sich der Abstand, wenn sich $d$ verdoppelt, auf
\SI{\val{s134-p4-d}}{\nano\metre}.}
```
Proposed:
```tex
halbiert sich der Abstand, wenn sich $d$ auf
\SI{\val{s134-p4-d}}{\nano\metre} verdoppelt.}
```
Reason: "auf …" trails after the verb and can be read as the new fringe spacing.

**F197** · Where: ch13_04_solutions.tex:82–83 · Severity: suggestion · Pattern: B
Now:
```tex
Lichtgeschwindigkeit, langsam genug für die klassische kinetische Energie, und
Gl.~\ref{eq-ch13-mat-electron} reicht aus.}
```
Proposed:
```tex
Lichtgeschwindigkeit; das ist langsam genug für die klassische kinetische Energie, und
Gl.~\ref{eq-ch13-mat-electron} reicht aus.}
```
Reason: verbless apposition, then ", und" with a new subject.

**F198** · Where: ch13_04_solutions.tex:97 · Severity: suggestion · Pattern: E
Now:
```tex
dass man keinen Ball je sich bewegen sähe.}
```
Proposed:
```tex
dass man ihn nie in Bewegung sähe.}
```
Reason: "keinen Ball je sich bewegen" is not German word order.

**F199** · Where: ch13_04_solutions.tex:125–126 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Der größte Gangunterschied, $d$, tritt bei $\theta=\SI{\val{s134-c2-th}}{\degree}$ auf, entlang der
Oberfläche;
```
Proposed:
```tex
(b) Der größte Gangunterschied $d$ tritt bei $\theta=\SI{\val{s134-c2-th}}{\degree}$ auf, also entlang der
Oberfläche;
```
Reason: comma apposition of a symbol; the trailing place phrase needs a link.

**F200** · Where: ch13_04_solutions.tex:132–134 · Severity: should-fix · Pattern: B
Now:
```tex
Dasselbe Ergebnis folgt aus
$V\propto\lambda^{-2}$ mit der De-Broglie-Wellenlänge bei \SI{\val{s134-dg-V}}{\volt},
\SI{\val{s134-lam54-nm}}{\nano\metre}, als
```
Proposed:
```tex
Dasselbe Ergebnis folgt aus
$V\propto\lambda^{-2}$ mit der De-Broglie-Wellenlänge von \SI{\val{s134-lam54-nm}}{\nano\metre} bei
\SI{\val{s134-dg-V}}{\volt}:
```
Reason: two values side by side with only a comma, then "als" introduces the calculation.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 6 | 13 | 19 |
| B trailing appositions, formulas or values misplaced (§3c) | 35 | 71 | 106 |
| C nested relatives, participle chains, ambiguous relative pronouns | 14 | 14 | 28 |
| D calques | 0 | 17 | 17 |
| E English information order | 4 | 12 | 16 |
| F same stem twice | 0 | 7 | 7 |
| G nominal style | 1 | 6 | 7 |
| **Total** | **60** | **140** | **200** |

Paragraphs: 251 units (blank-line blocks of the four sections and the opener with at least eight words of prose,
captions and boxes included, and each practice item and solution counted once; counted by script). 57 contain at
least one should-fix: **22.7 %**. With suggestions, 148 units (59.0 %) carry a flag.

Not flagged on purpose: short relatives that read normally ("das das Auge wahrnimmt"), the "man" in a few
derivation sentences (register, §3), locked terms (Isofläche, Gleichverteilungssatz, Gegenspannung), the Nobel
citations in quotation marks, displayed equations followed by "hat" or "ist" where only a period inside the display
would fix the order, and sentences that are merely phrased differently from how I would phrase them. Outside this
role: 13.1, line 448 ("UKW-Radiosender in den Vereinigten Staaten") is a US-only reference of OS's pattern P1; the
German FM band is nearly the same, but the values come from `\val` and would need a German string, so I leave it to
the P1 scan.

## Verdict

Chapter 13 is correct, terminologically clean German, and its derivations, worked-example solutions and most
solutions read naturally. To a German professor of physical chemistry it still reads like a careful translation in
about one paragraph in four, more often than Chapter 10 (one in six): the dominant fault is again the English
apposition of values, formulas and defined terms after the verb or between subject and verb (more than half the
flags), followed by relative pronouns that can be read two ways ("die die", "die sie", "die es"; 28 flags, most
of them from the translation itself rather than from any rewrite). The stiffness clusters in the wave definitions
of 13.1, the blackbody and photoelectric passages of 13.2, and the number-carrying practice statements.

## For OS

Every proposal was checked against `book/src/ch13_*.tex`; each keeps all statements, conditions, signs and
numbers. Three rewrites shift a word of meaning slightly and need your eye:

1. F85 (13.2, closing paragraph): "in der Größe, in die es gehört" for "the quantity that needs it". The present
   "die es braucht" is ambiguous (either pronoun can be the subject); if "gehört" is too weak, the alternative is
   "in der Größe, die auf das $2\pi$ angewiesen ist" or leaving the sentence.
2. F132 (13.3, Einstein model): "die nach der Überlegung … zu erwarten ist" for "that the reasoning … predicts",
   chosen to remove "die die Überlegung" (both feminine). "Vorhersagen" is lost; the claim is the same.
3. F106 (13.3, Kirchhoff box): "muss man … nur die Stoffe finden" adds "finden". The English says "needs only the
   substances", which has the same oddity; if you prefer, this goes to English 2.1 as well.
