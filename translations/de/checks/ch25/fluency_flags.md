# Fluency flags, Chapter 25 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`)
- Date: 2026-11-24
- Rules read in full: `translations/de/agents/checker_fluency_de.md`, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/spec/termbase_de_book.md`,
  `translations/de/checks/ch10/fluency_sample_os.md` (pronoun rule), CLAUDE.md rules 1–3; model format
  `translations/de/checks/ch10/fluency_flags.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch25_opener.tex`,
  `ch25_01.tex` … `ch25_04.tex`, `ch25_01_practice.tex` … `ch25_04_practice.tex`, `ch25_01_solutions.tex` …
  `ch25_04_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script, files read in text mode). Every
  macro, `\val`, `\SI`, `\ref`, `\label`, `\term` and number is kept; no number is typed. No rewrite leaves a
  relative pronoun that can point to two nouns or be read as subject or object (OS, 2026-11-24).
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains and ambiguous pronouns; (D) calques; (E) English
  information order; (F) the same stem twice; (G) nominal style.

## Flags

### ch25_opener.tex

**F1** · Where: ch25_opener.tex:6–8 · Severity: suggestion · Pattern: D
Now:
```tex
erklärt, warum die molare Wärmekapazität von
Stickstoff bei konstantem Volumen nahe Raumtemperatur etwa $\frac{5}{2}R$ beträgt, gegenüber
$\frac{3}{2}R$ für Helium.
```
Proposed:
```tex
erklärt, warum Stickstoff bei etwa Raumtemperatur eine molare Wärmekapazität bei konstantem
Volumen von ungefähr $\frac{5}{2}R$ hat, Helium dagegen eine von $\frac{3}{2}R$.
```
Reason: "gegenüber … für Helium" is an English "against" tail; termbase G fixes "near room temperature" as "bei etwa Raumtemperatur".

### ch25_01.tex

**F2** · Where: ch25_01.tex:16–17 · Severity: should-fix · Pattern: D
Now:
```tex
Unter allen Möglichkeiten, wie viele Moleküle eine feste Energie unter
sich aufteilen können, liegen
```
Proposed:
```tex
Unter allen Möglichkeiten, eine feste Energie auf viele Moleküle
aufzuteilen, liegen
```
Reason: "wie viele Moleküle" first reads as "how many molecules".

**F3** · Where: ch25_01.tex:18–20 · Severity: should-fix · Pattern: C
Now:
```tex
dieser Konfiguration wird von der Umgebung festgelegt, deren Zahl von Mikrozuständen jedes Mal mit dem Faktor
$\exp(-\Delta\varepsilon/(k_\mathrm{B}T))$ multipliziert wird, wenn ein Molekül ihr die Energie
$\Delta\varepsilon$ entnimmt.
```
Proposed:
```tex
dieser Konfiguration wird von der Umgebung festgelegt. Entnimmt ein Molekül der Umgebung die
Energie $\Delta\varepsilon$, so wird die Zahl der Mikrozustände der Umgebung mit dem Faktor
$\exp(-\Delta\varepsilon/(k_\mathrm{B}T))$ multipliziert.
```
Reason: the central mechanism sits in a relative clause bracketed by "jedes Mal … wenn".

**F4** · Where: ch25_01.tex:24–27 · Severity: suggestion · Pattern: B
Now:
```tex
Wir machen die Würfel unterscheidbar,
einen roten und einen blauen, sodass sich eine rote \val{s251-dice-ex-r} mit einer blauen
\val{s251-dice-ex-b} von einer roten \val{s251-dice-ex-b} mit einer blauen \val{s251-dice-ex-r}
unterscheidet.
```
Proposed:
```tex
Wir machen die Würfel unterscheidbar:
Einer ist rot, der andere blau. So unterscheidet sich eine rote \val{s251-dice-ex-r} mit einer blauen
\val{s251-dice-ex-b} von einer roten \val{s251-dice-ex-b} mit einer blauen \val{s251-dice-ex-r}.
```
Reason: the accusative apposition "einen roten und einen blauen" hangs on an adjective.

**F5** · Where: ch25_01.tex:27–28 · Severity: suggestion · Pattern: E
Now:
```tex
Das geordnete Paar der Augenzahlen ist dann, in der Sprache von
Abschnitt~\ref{sec-ch04-spontaneous}, der Mikrozustand dieses kleinen Systems.
```
Proposed:
```tex
In der Sprache von Abschnitt~\ref{sec-ch04-spontaneous} ist das
geordnete Paar der Augenzahlen dann der Mikrozustand dieses kleinen Systems.
```
Reason: the frame belongs in front, not between "ist" and its predicate.

**F6** · Where: ch25_01.tex:28–29 · Severity: suggestion · Pattern: B
Now:
```tex
Die Summe der
Augenzahlen ist sein Makrozustand, das Einzige, was ein Spieler festhält, der nur die Summe abliest.
```
Proposed:
```tex
Die Summe der
Augenzahlen ist sein Makrozustand; ein Spieler, der nur die Summe abliest, hält nichts anderes fest.
```
Reason: trailing apposition with a relative clause split from "Spieler".

**F7** · Where: ch25_01.tex:38–39 · Severity: suggestion · Pattern: B
Now:
```tex
verlangt auf jedem Würfel eine
\val{s251-dice-f1}, ein einziges geordnetes Paar.
```
Proposed:
```tex
verlangt auf jedem Würfel eine
\val{s251-dice-f1}; das ist ein einziges geordnetes Paar.
```
Reason: trailing nominative apposition without a reference noun.

**F8** · Where: ch25_01.tex:41–43 · Severity: suggestion · Pattern: C
Now:
```tex
Die Zahl der geordneten Paare, die
eine Summe ergeben, ist ihre Multiplizität, und ihre Wahrscheinlichkeit ist die Multiplizität
geteilt durch die \val{s251-dice-pairs} Paare.
```
Proposed:
```tex
Die Zahl der geordneten Paare, die
eine Summe ergeben, ist die Multiplizität dieser Summe. Ihre Wahrscheinlichkeit ist die
Multiplizität, geteilt durch die \val{s251-dice-pairs} Paare.
```
Reason: "ihre Multiplizität" can point to the pairs as well as to the sum.

**F9** · Where: ch25_01.tex:53 · Severity: should-fix · Pattern: B
Now:
```tex
ist fest, eine Bedingung, die es bei den Würfeln nicht gab.
```
Proposed:
```tex
ist fest; diese Bedingung gab es bei den Würfeln nicht.
```
Reason: ", eine Bedingung, die" is the trailing apposition the role file names.

**F10** · Where: ch25_01.tex:54–55 · Severity: should-fix · Pattern: C
Now:
```tex
halten wir nur fest, wie viele Moleküle jedes Niveau besetzen, und diese Besetzungen spielen die
Rolle, die bei den Würfeln die Summe spielte.
```
Proposed:
```tex
halten wir nur fest, wie viele Moleküle jedes Niveau besetzen. Diese Besetzungen übernehmen die
Rolle der Summe bei den Würfeln.
```
Reason: in "die Rolle, die … die Summe spielte" either "die" can be the subject.

**F11** · Where: ch25_01.tex:66–67 · Severity: suggestion · Pattern: D
Now:
```tex
die Niveaus tragen den Index $i$, wo
Gl.~\ref{eq-ch04-spo-binom} für die linke Hälfte des Kastens $N_\mathrm{L}$ schrieb.
```
Proposed:
```tex
der Index $i$ der Niveaus tritt an die
Stelle des L, mit dem Gl.~\ref{eq-ch04-spo-binom} in $N_\mathrm{L}$ die linke Hälfte des Kastens bezeichnete.
```
Reason: "wo" renders English "where" (= whereas).

**F12** · Where: ch25_01.tex:90 · Severity: suggestion · Pattern: D
Now:
```tex
wobei das Produktzeichen $\prod_i$ für die Multiplikation ist, was $\sum_i$ für die Addition ist.
```
Proposed:
```tex
wobei das Produktzeichen $\prod_i$ für die Multiplikation dasselbe leistet wie $\sum_i$ für die Addition.
```
Reason: the "is to … what … is to" frame ends on two bare "ist".

**F13** · Where: ch25_01.tex:91–93 · Severity: should-fix · Pattern: C
Now:
```tex
Wir stellen die $N$ Moleküle in
einer der $N!$ möglichen Reihenfolgen auf, wobei $N!$, gelesen „$N$ Fakultät“, das Produkt
$1\times2\times\cdots\times N$ ist, und setzen die ersten
```
Proposed:
```tex
Wir stellen die $N$ Moleküle in
einer der $N!$ möglichen Reihenfolgen auf ($N!$, gelesen „$N$ Fakultät“, ist das Produkt
$1\times2\times\cdots\times N$) und setzen die ersten
```
Reason: the "wobei" clause splits "stellen … auf" from "und setzen"; "und setzen" then seems to belong to the "wobei" clause.

**F14** · Where: ch25_01.tex:98–100 · Severity: suggestion · Pattern: B
Now:
```tex
Für zwei Niveaus, mit $N_1=N-N_0$, wird
Gl.~\ref{eq-ch25-bol-weight} zu $N!/[N_0!\,(N-N_0)!]$, der Abzählung von
Gl.~\ref{eq-ch04-spo-binom} mit Niveau 0 anstelle der linken Hälfte des Kastens.
```
Proposed:
```tex
Für zwei Niveaus mit $N_1=N-N_0$ wird
Gl.~\ref{eq-ch25-bol-weight} zu $N!/[N_0!\,(N-N_0)!]$. Das ist die Abzählung von
Gl.~\ref{eq-ch04-spo-binom}, mit Niveau 0 anstelle der linken Hälfte des Kastens.
```
Reason: dative apposition after the result formula.

**F15** · Where: ch25_01.tex:105–107 · Severity: should-fix · Pattern: C
Now:
```tex
Ein Modell, das klein genug ist, um es von Hand abzuzählen, nämlich
sieben Moleküle, die sich vier Energiequanten auf einer äquidistanten Leiter teilen, hat fünf
Konfigurationen.
```
Proposed:
```tex
Als Modell, das klein genug ist, um es von Hand abzuzählen, nehmen wir
sieben Moleküle, die sich vier Energiequanten auf einer äquidistanten Leiter teilen; dieses Modell hat fünf
Konfigurationen.
```
Reason: 22 words of relative clauses and apposition between subject and verb.

**F16** · Where: ch25_01.tex:133–135 · Severity: should-fix · Pattern: B
Now:
```tex
und die Konfiguration
(\val{s251-we-best}) allein enthält \val{s251-we-best-w} davon, also die Wahrscheinlichkeit
\val{s251-we-best-p}.
```
Proposed:
```tex
und die Konfiguration
(\val{s251-we-best}) allein enthält \val{s251-we-best-w} davon; sie tritt also mit der Wahrscheinlichkeit
\val{s251-we-best-p} auf.
```
Reason: the apposition makes the configuration "contain" a probability.

**F17** · Where: ch25_01.tex:136–137 · Severity: suggestion · Pattern: B
Now:
```tex
Die Besetzungen der Konfiguration größten Gewichts,
\val{s251-we-best-n0}, \val{s251-we-best-n1} und \val{s251-we-best-n2}, werden
```
Proposed:
```tex
Die Besetzungen \val{s251-we-best-n0}, \val{s251-we-best-n1} und
\val{s251-we-best-n2} der Konfiguration größten Gewichts werden
```
Reason: §3c: the values name "die Besetzungen" and belong at that noun, not in commas before the verb.

**F18** · Where: ch25_01.tex:139–140 · Severity: suggestion · Pattern: D
Now:
```tex
Das nächsthöhere Niveau ist leer, wo eine
Exponentialfunktion ein halbes Molekül hinsetzen würde,
```
Proposed:
```tex
Das nächsthöhere Niveau ist leer, während eine
Exponentialfunktion dort ein halbes Molekül hinsetzen würde,
```
Reason: "wo" renders English "where" in the sense of "whereas".

**F19** · Where: ch25_01.tex:167–168 · Severity: should-fix · Pattern: C
Now:
```tex
Verteilen wir sie
dagegen als einzelne Quanten
```
Proposed:
```tex
Verteilen wir die Energie
dagegen als einzelne Quanten
```
Reason: "sie" follows "Moleküle … zusammengedrängt" and first reads as the molecules.

**F20** · Where: ch25_01.tex:172–173 · Severity: suggestion · Pattern: B
Now:
```tex
Nach den Regeln für den Logarithmus eines Quotienten und eines Produkts,
$\ln(a/b)=\ln a-\ln b$ und $\ln(ab)=\ln a+\ln b$, folgt
```
Proposed:
```tex
Nach den Regeln $\ln(a/b)=\ln a-\ln b$ und $\ln(ab)=\ln a+\ln b$ für den
Logarithmus eines Quotienten und eines Produkts folgt
```
Reason: §3c: the formulas name the rules.

**F21** · Where: ch25_01.tex:206–209 · Severity: suggestion · Pattern: E
Now:
```tex
Bei einem Mol Moleküle sind die Mikrozustände, deren Besetzung des
Grundniveaus um \val{s251-mole-dev}\,\% der Moleküle hinter der wahrscheinlichsten zurückbleibt, um
den Faktor $10^{\val{s251-mole-lg-m}\times10^{\val{s251-mole-lg-e}}}$ weniger zahlreich als die am
Maximum.
```
Proposed:
```tex
Bei einem Mol Moleküle betrachten wir die Mikrozustände, deren Besetzung des
Grundniveaus um \val{s251-mole-dev}\,\% der Moleküle hinter der wahrscheinlichsten zurückbleibt. Sie sind um
den Faktor $10^{\val{s251-mole-lg-m}\times10^{\val{s251-mole-lg-e}}}$ seltener als die Mikrozustände am
Maximum.
```
Reason: "sind … weniger zahlreich" brackets a 15-word relative clause; "seltener" is the German comparative.

**F22** · Where: ch25_01.tex:230–232 · Severity: suggestion · Pattern: D
Now:
```tex
Ein Weg, den Herleitung~\ref{der-ch25-bol-lagrange} geht, macht
$\ln W$ mit der Methode der Lagrange-Multiplikatoren so groß, wie die beiden Bedingungen es
zulassen.
```
Proposed:
```tex
Herleitung~\ref{der-ch25-bol-lagrange} geht einen Weg über die Methode der
Lagrange-Multiplikatoren: Sie macht $\ln W$ so groß, wie die beiden Bedingungen es
zulassen.
```
Reason: "ein Weg … macht $\ln W$ groß" renders "one route … maximizes"; the derivation is the actor.

**F23** · Where: ch25_01.tex:245–246 · Severity: suggestion · Pattern: B
Now:
```tex
ist die gewöhnliche Ableitung von $F$ nach $N_i$,
gebildet, während jede andere Besetzung festgehalten wird
```
Proposed:
```tex
ist die gewöhnliche Ableitung von $F$ nach $N_i$,
bei der jede andere Besetzung festgehalten wird
```
Reason: the trailing participle "gebildet, während" is an English afterthought.

**F24** · Where: ch25_01.tex:260–262 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Änderung irgendeiner anderen Besetzung, bei der $N_0$
und $N_1$ so nachgeführt werden, dass die Bedingungen erhalten bleiben, ändert $F$ dann nur über die
Ableitung von $F$ nach dieser Besetzung, und am Maximum muss diese Änderung verschwinden.
```
Proposed:
```tex
Ändern wir dann irgendeine andere Besetzung und führen $N_0$
und $N_1$ so nach, dass die Bedingungen erhalten bleiben, so ändert sich $F$ nur über die
Ableitung von $F$ nach dieser Besetzung. Am Maximum muss diese Änderung verschwinden.
```
Reason: nominal subject with two nested clauses before the verb, then an ", und" chain.

**F25** · Where: ch25_01.tex:267–268 · Severity: suggestion · Pattern: B
Now:
```tex
Mit
$\mathrm{d}(x\ln x)/\mathrm{d}x=\ln x+1$, aus der Produktregel, ist
```
Proposed:
```tex
Mit
$\mathrm{d}(x\ln x)/\mathrm{d}x=\ln x+1$ (Produktregel) ist
```
Reason: the source of the formula interrupts between formula and verb.

**F26** · Where: ch25_01.tex:288–289 · Severity: suggestion · Pattern: C
Now:
```tex
sodass ihr
$\ln W$ als $S/k_\mathrm{B}$ dienen kann
```
Proposed:
```tex
sodass das
$\ln W$ dieser Konfiguration als $S/k_\mathrm{B}$ dienen kann
```
Reason: "ihr" can point to the sample or to the configuration.

**F27** · Where: ch25_01.tex:290 · Severity: suggestion · Pattern: D
Now:
```tex
tritt die Energie als Wärme ein
```
Proposed:
```tex
wird die Energie als Wärme zugeführt
```
Reason: "tritt … ein" renders "enters"; energy is supplied as heat.

**F28** · Where: ch25_01.tex:291–292 · Severity: suggestion · Pattern: B
Now:
```tex
oder $\beta=1/(k_\mathrm{B}T)$, in
$\mathrm{J^{-1}}$, sodass
```
Proposed:
```tex
oder $\beta=1/(k_\mathrm{B}T)$ mit der Einheit
$\mathrm{J^{-1}}$, sodass
```
Reason: the bare unit apposition ", in J⁻¹," is English shorthand.

**F29** · Where: ch25_01.tex:317–318 · Severity: should-fix · Pattern: G
Now:
```tex
(2)~Die Umgebung ist so groß, dass die Aufnahme oder Abgabe
der Energie, die ein Molekül für einen Schritt braucht, ihre Temperatur $T$ nicht ändert;
```
Proposed:
```tex
(2)~Die Umgebung ist so groß, dass sich ihre Temperatur $T$ nicht
ändert, wenn sie die Energie für einen Schritt des Moleküls aufnimmt oder abgibt;
```
Reason: nominal subject "die Aufnahme oder Abgabe der Energie, die …"; "ihre" then has four candidates.

**F30** · Where: ch25_01.tex:336–339 · Severity: should-fix · Pattern: C
Now:
```tex
Weil sie groß
ist, gibt sie diese reversibel und bei der konstanten Temperatur $T$ ab (Annahme~2), und
Gl.~\ref{eq-ch04-ent-def}, mit der von der Umgebung aufgenommenen Wärme gleich $-\Delta\varepsilon$,
ergibt für ihre Entropieänderung $\Delta S_\mathrm{Umg}=-\Delta\varepsilon/T$.
```
Proposed:
```tex
Weil sie groß
ist, gibt sie diese reversibel und bei der konstanten Temperatur $T$ ab (Annahme~2). Setzen wir in
Gl.~\ref{eq-ch04-ent-def} die von der Umgebung aufgenommene Wärme gleich $-\Delta\varepsilon$, so
ergibt sich für die Entropieänderung der Umgebung $\Delta S_\mathrm{Umg}=-\Delta\varepsilon/T$.
```
Reason: "Gl. …, mit der …" reads first as a relative clause on the equation; the insertion separates subject and verb.

**F31** · Where: ch25_01.tex:361 · Severity: suggestion · Pattern: F
Now:
```tex
Das Verhältnis von Gl.~\ref{eq-ch25-bol-ratio} verhält sich in seinen Grenzfällen, wie es soll.
```
Proposed:
```tex
In seinen Grenzfällen liefert das Verhältnis von Gl.~\ref{eq-ch25-bol-ratio} das Erwartete.
```
Reason: "Verhältnis verhält sich" repeats the stem.

**F32** · Where: ch25_01.tex:362 · Severity: suggestion · Pattern: D
Now:
```tex
im Verhältnis ihrer Zahlen von Zuständen, $g_i/g_j$.
```
Proposed:
```tex
im Verhältnis $g_i/g_j$ der Zahl ihrer Zustände.
```
Reason: "Zahlen von Zuständen" renders "numbers of states"; the ratio trails as an apposition.

**F33** · Where: ch25_01.tex:370–371 · Severity: suggestion · Pattern: C
Now:
```tex
und sie tritt über Gl.~\ref{eq-ch04-ent-def} ein,
also über die Entropie, die die Umgebung mit der abgegebenen Wärme verliert.
```
Proposed:
```tex
und sie geht über Gl.~\ref{eq-ch04-ent-def} ein,
also über die Entropie, die der Umgebung mit der abgegebenen Wärme verloren geht.
```
Reason: "die die Umgebung … verliert" (OS, P3); a quantity "geht in eine Gleichung ein", it does not "tritt ein".

**F34** · Where: ch25_01.tex:371–374 · Severity: should-fix · Pattern: C
Now:
```tex
Als Abzählung gelesen,
besagt Herleitung~\ref{der-ch25-bol-ratio}, dass jedes $k_\mathrm{B}T$ an Energie, das die Umgebung
abgibt, ihre Zahl von Mikrozuständen durch den Faktor $\mathrm{e}$ teilt, woraus auch immer sie
besteht.
```
Proposed:
```tex
Als Abzählung gelesen,
besagt Herleitung~\ref{der-ch25-bol-ratio}: Gibt die Umgebung Energie ab, so teilt jedes
$k_\mathrm{B}T$ davon die Zahl ihrer Mikrozustände durch den Faktor $\mathrm{e}$, gleichgültig, woraus
sie besteht.
```
Reason: subject with a relative clause, "ihre Zahl von Mikrozuständen" and a trailing "woraus auch immer" in one "dass" clause.

**F35** · Where: ch25_01.tex:374–376 · Severity: should-fix · Pattern: A
Now:
```tex
dass die von der Umgebung
gewonnene Entropie genau wie $1/T$ von ihrer Temperatur abhängt, und diese Teilung durch $\mathrm{e}$
pro $k_\mathrm{B}T$ ist, was diese Aussage für die Zahl der Mikrozustände bedeutet.
```
Proposed:
```tex
dass die von der Umgebung
gewonnene Entropie genau wie $1/T$ von ihrer Temperatur abhängt. Für die Zahl der Mikrozustände
bedeutet diese Aussage die Teilung durch $\mathrm{e}$ pro $k_\mathrm{B}T$.
```
Reason: after "dass …, und" the reader expects a second "dass" clause; the verb-final "ist, was … bedeutet" is English.

**F36** · Where: ch25_01.tex:389–392 · Severity: should-fix · Pattern: B
Now:
```tex
Die Entropie der Umgebung ist $k_\mathrm{B}\ln W_\mathrm{Umg}$,
und jedes Joule Wärme, das die Umgebung aufnimmt, erhöht sie um $1/T$. Demnach ist $\beta$ der
Zuwachs von $\ln W_\mathrm{Umg}$ pro Joule Energie, das die Umgebung aufnimmt, ein Maß dafür, wie
steil ihre Zahl von Mikrozuständen mit ihrer Energie ansteigt.
```
Proposed:
```tex
Die Entropie der Umgebung ist $k_\mathrm{B}\ln W_\mathrm{Umg}$;
nimmt die Umgebung ein Joule Wärme auf, so steigt diese Entropie um $1/T$. Demnach ist $\beta$ der
Zuwachs von $\ln W_\mathrm{Umg}$ pro aufgenommenem Joule Energie. Die Größe $\beta$ misst also, wie
steil die Zahl der Mikrozustände der Umgebung mit ihrer Energie ansteigt.
```
Reason: "erhöht sie" can mean the entropy or the surroundings; ", ein Maß dafür" is a trailing apposition.

**F37** · Where: ch25_01.tex:399–401 · Severity: should-fix · Pattern: E
Now:
```tex
In Gl.~\ref{eq-ch25-bol-ratio} beschreibt
$T$ die Umgebung, mit der das Molekül Energie austauscht, und über sie, wie sich eine große Zahl von
Molekülen über ihre Niveaus verteilt.
```
Proposed:
```tex
In Gl.~\ref{eq-ch25-bol-ratio} beschreibt
$T$ die Umgebung, mit der das Molekül Energie austauscht. Über diese Umgebung beschreibt $T$ auch, wie sich eine große Zahl von
Molekülen über ihre Niveaus verteilt.
```
Reason: the elliptic "und über sie, wie …" has to be reconstructed from the English.

**F38** · Where: ch25_01.tex:417 · Severity: suggestion · Pattern: E
Now:
```tex
wobei die Summe im Nenner, ausgeschrieben, über alle Niveaus vom Grundniveau an aufwärts läuft,
```
Proposed:
```tex
wobei die Summe im Nenner über alle Niveaus vom Grundniveau an aufwärts läuft; ausgeschrieben lautet sie
```
Reason: the inserted "ausgeschrieben" belongs to the displayed expansion, not to the running of the sum.

**F39** · Where: ch25_01.tex:434–435 · Severity: suggestion · Pattern: B
Now:
```tex
Der Oszillator von Abschnitt~\ref{sec-ch13-photons} hat die äquidistante Leiter von
Beispiel~\ref{ex-ch25-bol-ladder}, einen Zustand pro Niveau, und seine Besetzungen werden pro Stufe
```
Proposed:
```tex
Der Oszillator von Abschnitt~\ref{sec-ch13-photons} hat die äquidistante Leiter von
Beispiel~\ref{ex-ch25-bol-ladder} mit einem Zustand pro Niveau; seine Besetzungen werden pro Stufe
```
Reason: accusative apposition plus ", und" chain.

**F40** · Where: ch25_01.tex:445–448 · Severity: should-fix · Pattern: B
Now:
```tex
Wir nehmen die äquidistante Leiter von Beispiel~\ref{ex-ch25-bol-ladder} bei
$k_\mathrm{B}T=\val{s251-dist-kT}\,\Delta\varepsilon$, der Temperatur, bei der die Anteile der
Moleküle in den Niveaus, jeweils mit ihrer Zahl von Quanten multipliziert, zusammen die
\val{s251-we-Q} Quanten pro \val{s251-we-N} Moleküle jenes Beispiels ergeben.
```
Proposed:
```tex
Wir nehmen die äquidistante Leiter von Beispiel~\ref{ex-ch25-bol-ladder} bei
$k_\mathrm{B}T=\val{s251-dist-kT}\,\Delta\varepsilon$. Bei dieser Temperatur ergeben die Anteile der
Moleküle in den Niveaus, jeweils mit der Zahl der Quanten des Niveaus multipliziert, zusammen die
\val{s251-we-Q} Quanten pro \val{s251-we-N} Moleküle jenes Beispiels.
```
Reason: the defining condition trails as an apposition with a relative clause and a participle insertion.

**F41** · Where: ch25_01.tex:451–453 · Severity: suggestion · Pattern: C
Now:
```tex
Der
erste dieser Werte ist die gepunktete Linie von Abbildung~\ref{fig-ch25-bol-narrow}, bei der das
Maximum für \val{s251-nar-n700} Moleküle liegt.
```
Proposed:
```tex
Der
erste dieser Werte ist die gepunktete Linie von Abbildung~\ref{fig-ch25-bol-narrow}; auf dieser Linie liegt das
Maximum für \val{s251-nar-n700} Moleküle.
```
Reason: "bei der" can point to the line or to the figure.

**F42** · Where: ch25_01.tex:455–458 · Severity: should-fix · Pattern: C
Now:
```tex
Ihr Grundniveau enthält \val{s251-big-n0} Moleküle gegenüber den
$\val{s251-nar-n700}/\val{s251-dist-sum}=\val{s251-big-b0}$, die die Boltzmann-Verteilung
vorhersagt, und keine ihrer vier tiefsten Besetzungen weicht um mehr als \val{s251-big-maxdiff}
Moleküle von der Vorhersage ab, in guter Übereinstimmung mit der Verteilung.
```
Proposed:
```tex
Ihr Grundniveau enthält \val{s251-big-n0} Moleküle; die Boltzmann-Verteilung sagt
$\val{s251-nar-n700}/\val{s251-dist-sum}=\val{s251-big-b0}$ vorher. Keine der vier tiefsten
Besetzungen dieser Konfiguration weicht um mehr als \val{s251-big-maxdiff}
Moleküle von der Vorhersage ab, in guter Übereinstimmung mit der Verteilung.
```
Reason: "die die" after a formula, then ", und keine ihrer" in a 45-word sentence.

### ch25_01_practice.tex

**F43** · Where: ch25_01_practice.tex:21–24 · Severity: suggestion · Pattern: E
Now:
```tex
geht von einem tieferen in ein höheres Energieniveau einer seiner Bewegungen über und entnimmt dabei die
Energie $\Delta\varepsilon=\val{s251-p7-de-m}\times10^{\val{s251-p7-de-e}}\ \mathrm{J}$ (ein für
diese Aufgabe gewählter Wert) dem umgebenden Wasser, dessen Menge so groß ist, dass seine Temperatur
gleich bleibt.
```
Proposed:
```tex
geht von einem tieferen in ein höheres Energieniveau einer seiner Bewegungen über. Dabei entnimmt es dem
umgebenden Wasser die Energie $\Delta\varepsilon=\val{s251-p7-de-m}\times10^{\val{s251-p7-de-e}}\ \mathrm{J}$ (ein für
diese Aufgabe gewählter Wert); die Menge des Wassers ist so groß, dass seine Temperatur
gleich bleibt.
```
Reason: the dative object comes after formula and parenthesis, and a relative clause hangs on it.

**F44** · Where: ch25_01_practice.tex:40–42 · Severity: suggestion · Pattern: B
Now:
```tex
Durch Pumpen wird das obere von zwei Niveaus gleicher Entartung in
einem Lasermedium mit \val{s251-p5-r}-mal so vielen Molekülen besetzt gehalten wie das untere, eine
Besetzungsinversion (Abschnitt~\ref{sec-ch23-lasers}).
```
Proposed:
```tex
In einem Lasermedium wird durch Pumpen das obere von zwei Niveaus gleicher Entartung
mit \val{s251-p5-r}-mal so vielen Molekülen besetzt gehalten wie das untere. Das ist eine
Besetzungsinversion (Abschnitt~\ref{sec-ch23-lasers}).
```
Reason: trailing nominative apposition after the comparative.

**F45** · Where: ch25_01_practice.tex:60–62 · Severity: suggestion · Pattern: F
Now:
```tex
Ein Modellkristall enthält \val{s251-c2-N} Moleküle mit je drei
Niveaus, $0$, $\Delta\varepsilon$ und $2\Delta\varepsilon$, und der Kristall enthält
\val{s251-c2-Q} Quanten.
```
Proposed:
```tex
Ein Modellkristall aus \val{s251-c2-N} Molekülen mit je drei
Niveaus ($0$, $\Delta\varepsilon$ und $2\Delta\varepsilon$) enthält
\val{s251-c2-Q} Quanten.
```
Reason: "enthält … und der Kristall enthält" repeats verb and subject.

### ch25_01_solutions.tex

**F46** · Where: ch25_01_solutions.tex:4–6 · Severity: should-fix · Pattern: C
Now:
```tex
Die Konfigurationen in ihrer Nähe, deren Besetzungen sich von ihren
eigenen nur um einen winzigen Bruchteil der Moleküle unterscheiden, enthalten zusammen fast alle
Mikrozustände,
```
Proposed:
```tex
Um die wahrscheinlichste Konfiguration herum liegen Konfigurationen, die sich in ihren
Besetzungen nur um einen winzigen Bruchteil der Moleküle von ihr unterscheiden. Zusammen enthalten diese Konfigurationen fast alle
Mikrozustände,
```
Reason: "ihrer Nähe" and "ihren eigenen" have no antecedent in the solution, which is read on its own.

**F47** · Where: ch25_01_solutions.tex:65–69 · Severity: should-fix · Pattern: A
Now:
```tex
ist gleich
1, wo $\val{s251-p3-th}\ \mathrm{K}/T=\ln\val{s251-c-g1}=\val{s251-p3-ln3}$ ist, also bei
$T=\SI{\val{s251-p3-Tx}}{\kelvin}$, wenn $k_\mathrm{B}T$ etwa das \val{s251-p3-kTgap}-Fache des
Abstands beträgt, und oberhalb dieser Temperatur ist es größer als 1, weil dort die Zahl der Zustände
den energetischen Nachteil überwiegt.
```
Proposed:
```tex
ist gleich
1, wenn $\val{s251-p3-th}\ \mathrm{K}/T=\ln\val{s251-c-g1}=\val{s251-p3-ln3}$ ist, also bei
$T=\SI{\val{s251-p3-Tx}}{\kelvin}$; dann beträgt $k_\mathrm{B}T$ etwa das \val{s251-p3-kTgap}-Fache des
Abstands. Oberhalb dieser Temperatur ist das Verhältnis größer als 1, weil dort die Zahl der Zustände
den energetischen Nachteil überwiegt.
```
Reason: "wo" (English "where") and four clauses chained to one main clause.

**F48** · Where: ch25_01_solutions.tex:80–81 · Severity: should-fix · Pattern: C
Now:
```tex
(c)~Das Verhältnis ist $\val{s251-c-g2}\,\mathrm{e}^{-x}$ mit
$x=\val{s251-p4-th}\ \mathrm{K}/T$, das bei jeder positiven Temperatur positiv ist, und es gilt
```
Proposed:
```tex
(c)~Das Verhältnis ist $\val{s251-c-g2}\,\mathrm{e}^{-x}$ mit
$x=\val{s251-p4-th}\ \mathrm{K}/T$. Bei jeder positiven Temperatur ist $x$ positiv, und es gilt
```
Reason: "das" can point to the ratio or to $x$.

### ch25_02.tex

**F49** · Where: ch25_02.tex:8–9 · Severity: suggestion · Pattern: A
Now:
```tex
doch
bei Raumtemperatur nutzt es nur die untersten Sprossen, und wie viele, hängt vom Molekül ab.
```
Proposed:
```tex
doch
bei Raumtemperatur nutzt es nur die untersten Sprossen. Wie viele es sind, hängt vom Molekül ab.
```
Reason: the elliptic "und wie viele, hängt" is English rhythm.

**F50** · Where: ch25_02.tex:14–15 · Severity: suggestion · Pattern: B
Now:
```tex
sitzen im
tiefsten Niveau, $v=0$, wie es
```
Proposed:
```tex
sitzen im
tiefsten Niveau ($v=0$), wie es
```
Reason: comma apposition of a label (§3c, parentheses at the noun).

**F51** · Where: ch25_02.tex:24–26 · Severity: should-fix · Pattern: C
Now:
```tex
Für die beiden Bewegungen,
deren Niveaus weit auseinanderliegen, die der Elektronen eines Atoms oder Moleküls und die Schwingung
einer Bindung, ist sie eine kurze Summe aus wenigen Termen.
```
Proposed:
```tex
Bei zwei Bewegungen
liegen die Niveaus weit auseinander: bei der Bewegung der Elektronen eines Atoms oder Moleküls und bei der Schwingung
einer Bindung. Für diese beiden ist die Summe kurz und besteht aus wenigen Termen.
```
Reason: "die der Elektronen" reads first as a relative pronoun; the apposition stands between the subject phrase and the verb.

**F52** · Where: ch25_02.tex:43–44 · Severity: suggestion · Pattern: B
Now:
```tex
Ein Niveau $i$ aus $g_i$ Zuständen, seiner Entartung
(Abschnitt~\ref{sec-ch15-tunneling}), trägt
```
Proposed:
```tex
Ein Niveau $i$ mit der Entartung $g_i$
(Abschnitt~\ref{sec-ch15-tunneling}), also aus $g_i$ Zuständen, trägt
```
Reason: the dative apposition "seiner Entartung" seems to name the states, not their number.

**F53** · Where: ch25_02.tex:50–51 · Severity: suggestion · Pattern: B
Now:
```tex
die Niveaus vom tiefsten, $i=0$, an
aufwärts nummeriert sind
```
Proposed:
```tex
die Niveaus vom tiefsten ($i=0$) an
aufwärts nummeriert sind
```
Reason: the comma apposition splits "vom … an".

**F54** · Where: ch25_02.tex:60–62 · Severity: should-fix · Pattern: B
Now:
```tex
und wir erhalten das Verhältnis von Abschnitt~\ref{sec-ch25-boltzmann} zurück,
$(g_i/g_j)\,\mathrm{e}^{-\beta(\varepsilon_i-\varepsilon_j)}$, das Besetzungsverhältnis in
Gl.~\ref{eq-ch22-lig-pop}.
```
Proposed:
```tex
und wir erhalten das Verhältnis
$(g_i/g_j)\,\mathrm{e}^{-\beta(\varepsilon_i-\varepsilon_j)}$ von Abschnitt~\ref{sec-ch25-boltzmann} zurück; es ist das Besetzungsverhältnis in
Gl.~\ref{eq-ch22-lig-pop}.
```
Reason: P4: the formula names "das Verhältnis" but stands after the verb particle, followed by a second apposition.

**F55** · Where: ch25_02.tex:63–64 · Severity: suggestion · Pattern: D
Now:
```tex
Diese Antwort braucht den
Anteil jedes Niveaus und damit $q$;
```
Proposed:
```tex
Für diese Antwort brauchen wir den
Anteil jedes Niveaus und damit $q$;
```
Reason: "die Antwort braucht" renders "the answer needs".

**F56** · Where: ch25_02.tex:72–73 · Severity: suggestion · Pattern: D
Now:
```tex
Wie viel
kleiner, hängt davon ab, wie die Energie des Niveaus im Vergleich zu $k_\mathrm{B}T$ liegt.
```
Proposed:
```tex
Wie viel
kleiner, hängt davon ab, wie groß die Energie des Niveaus gegenüber $k_\mathrm{B}T$ ist.
```
Reason: "wie … im Vergleich zu … liegt" renders "how … compares with".

**F57** · Where: ch25_02.tex:86–87 · Severity: suggestion · Pattern: F
Now:
```tex
so wächst $x$ für jedes Niveau über dem tiefsten
über alle Grenzen
```
Proposed:
```tex
so wächst $x$ für jedes höhere Niveau
über alle Grenzen
```
Reason: "über dem tiefsten über alle Grenzen".

**F58** · Where: ch25_02.tex:101–102 · Severity: suggestion · Pattern: D
Now:
```tex
Zwischen den Grenzfällen ordnen sich die Terme von $q$ danach, wie jedes Niveau im Vergleich zu
$k_\mathrm{B}T$ liegt.
```
Proposed:
```tex
Zwischen den Grenzfällen hängt jeder Term von $q$ davon ab, wo sein Niveau gegenüber
$k_\mathrm{B}T$ liegt.
```
Reason: "ordnen sich … danach" renders "sort themselves by".

**F59** · Where: ch25_02.tex:109–110 · Severity: should-fix · Pattern: C
Now:
```tex
$q$ ist also die Zahl der Zustände, die alle
Moleküle aufnehmen würden, wenn
```
Proposed:
```tex
$q$ ist also die Zahl der Zustände, in denen alle
Moleküle Platz fänden, wenn
```
Reason: "die alle Moleküle aufnehmen würden" reads as subject or object (pronoun rule).

**F60** · Where: ch25_02.tex:111–113 · Severity: suggestion · Pattern: B
Now:
```tex
ist $q=\val{s252-qe-i2-q}$, sein einziger
tiefster Zustand enthält also $1/\val{s252-qe-i2-q}$ der Moleküle, die \val{s252-i2-v0-pct}\,\% aus
dem ersten Absatz.
```
Proposed:
```tex
ist $q=\val{s252-qe-i2-q}$; sein einziger
tiefster Zustand enthält also $1/\val{s252-qe-i2-q}$ der Moleküle, das sind die \val{s252-i2-v0-pct}\,\% aus
dem ersten Absatz.
```
Reason: comma splice and a verbless trailing apposition.

**F61** · Where: ch25_02.tex:116–117 · Severity: suggestion · Pattern: B
Now:
```tex
Hier
behandeln wir den entgegengesetzten Fall, Niveaus mit so großen Abständen,
```
Proposed:
```tex
Hier
behandeln wir den entgegengesetzten Fall: Niveaus mit so großen Abständen,
```
Reason: the apposition is the content; a colon marks it.

**F62** · Where: ch25_02.tex:118 · Severity: suggestion · Pattern: D
Now:
```tex
Dann bleibt $q$ innerhalb weniger Einheiten von $g_0$,
```
Proposed:
```tex
Dann übersteigt $q$ den Wert $g_0$ höchstens um wenige Einheiten,
```
Reason: "innerhalb weniger Einheiten von" renders "within a few units of" ($q\ge g_0$, stated above).

**F63** · Where: ch25_02.tex:124–125 · Severity: suggestion · Pattern: B
Now:
```tex
endet auf $3\mathrm{p}^5$, ein
Elektron weniger als eine volle Unterschale, und ergibt
```
Proposed:
```tex
endet auf $3\mathrm{p}^5$ (ein
Elektron weniger als eine volle Unterschale) und ergibt
```
Reason: nominative apposition between the two verbs.

**F64** · Where: ch25_02.tex:153–154 · Severity: suggestion · Pattern: B
Now:
```tex
mit ihren Grenzwerten bei tiefer und bei hoher Temperatur, \val{s252-cl-g0}
  und \val{s252-cl-gsum}, als gestrichelten Linien.
```
Proposed:
```tex
mit ihren Grenzwerten \val{s252-cl-g0} bei tiefer und \val{s252-cl-gsum} bei hoher
  Temperatur als gestrichelten Linien.
```
Reason: §3c: the values name the limits.

**F65** · Where: ch25_02.tex:162 · Severity: suggestion · Pattern: B
Now:
```tex
Der Anteil der Atome im oberen Niveau, Gl.~\ref{eq-ch25-par-pop} mit $i=1$, beträgt
```
Proposed:
```tex
Der Anteil der Atome im oberen Niveau beträgt nach Gl.~\ref{eq-ch25-par-pop} mit $i=1$
```
Reason: an equation reference as apposition between subject and verb.

**F66** · Where: ch25_02.tex:164–165 · Severity: suggestion · Pattern: F
Now:
```tex
so nähert sich der Anteil dem Wert
$g_1/(g_0+g_1)=\val{s252-cl-ceil}$, einem Drittel, und überschreitet ihn nie
```
Proposed:
```tex
so strebt der Anteil gegen
$g_1/(g_0+g_1)=\val{s252-cl-ceil}$, also ein Drittel, und überschreitet diesen Wert nie
```
Reason: "Nähert sich …, so nähert sich …"; "ihn" is far from "Wert".

**F67** · Where: ch25_02.tex:168–169 · Severity: suggestion · Pattern: A
Now:
```tex
wird es durch Erwärmen nie das stärker besetzte, und die Besetzungsinversion, die ein Laser
braucht (Abschnitt~\ref{sec-ch23-lasers}), verlangt
```
Proposed:
```tex
wird es durch Erwärmen nie das stärker besetzte. Die Besetzungsinversion, auf die ein Laser
angewiesen ist (Abschnitt~\ref{sec-ch23-lasers}), verlangt
```
Reason: a new statement chained with ", und"; "die ein Laser braucht" can be read either way round.

**F68** · Where: ch25_02.tex:174–177 · Severity: should-fix · Pattern: B
Now:
```tex
Welcher
Anteil der Chloratome befindet sich bei \SI{\val{s252-Troom}}{\kelvin} und in einer
Methan-Luft-Flamme bei \SI{\val{s252-Tflame}}{\kelvin}, einer über einem Flachbrenner gemessenen
Temperatur, im oberen Feinstrukturniveau, und wie groß ist $q_\mathrm{E}$ jeweils?
```
Proposed:
```tex
Die
Temperatur einer Methan-Luft-Flamme über einem Flachbrenner wurde zu \SI{\val{s252-Tflame}}{\kelvin}
gemessen. Welcher Anteil der Chloratome befindet sich bei \SI{\val{s252-Troom}}{\kelvin} und in dieser
Flamme im oberen Feinstrukturniveau, und wie groß ist $q_\mathrm{E}$ jeweils?
```
Reason: a participle apposition separates "befindet sich" from "im oberen Feinstrukturniveau" by 20 words.

**F69** · Where: ch25_02.tex:226 · Severity: suggestion · Pattern: D
Now:
```tex
liegen meist Elektronenvolt über dem Grundzustand
```
Proposed:
```tex
liegen meist einige Elektronenvolt über dem Grundzustand
```
Reason: "Elektronenvolt über" without a quantifier renders "electronvolts above" (see "For OS").

**F70** · Where: ch25_02.tex:231–232 · Severity: suggestion · Pattern: E
Now:
```tex
Ein Molekül, in dem alle Elektronen gepaart sind, wie Stickstoff,
hat
```
Proposed:
```tex
Ein Molekül wie Stickstoff, in dem alle Elektronen gepaart sind,
hat
```
Reason: "wie Stickstoff" after the relative clause seems to compare with the electrons.

**F71** · Where: ch25_02.tex:237–238 · Severity: suggestion · Pattern: B
Now:
```tex
(Abschnitt~\ref{sec-ch19-diatomics}), ein Triplett der Multiplizität $2S+1=\val{s252-o2-gx}$
(Abschnitt~\ref{sec-ch18-terms}).
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch19-diatomics}); er ist ein Triplett der Multiplizität $2S+1=\val{s252-o2-gx}$
(Abschnitt~\ref{sec-ch18-terms}).
```
Reason: trailing apposition after a reference.

**F72** · Where: ch25_02.tex:268–272 · Severity: should-fix · Pattern: C
Now:
```tex
  \Theta_\mathrm{V}=\frac{hc\tilde\nu_\mathrm{e}}{k_\mathrm{B}},
  \label{eq-ch25-par-thetav}
\end{equation}
die die Rolle spielt, die die Einstein-Temperatur $\Theta_\mathrm{E}$ für einen Festkörper spielte
(Abschnitt~\ref{sec-ch13-discrete}).
```
Proposed:
```tex
  \Theta_\mathrm{V}=\frac{hc\tilde\nu_\mathrm{e}}{k_\mathrm{B}}.
  \label{eq-ch25-par-thetav}
\end{equation}
Diese Temperatur spielt dieselbe Rolle wie die Einstein-Temperatur $\Theta_\mathrm{E}$ für einen Festkörper
(Abschnitt~\ref{sec-ch13-discrete}).
```
Reason: two "die die" in one clause (OS, P3), and "die Rolle, die die Einstein-Temperatur … spielte" reads either way round.

**F73** · Where: ch25_02.tex:272–274 · Severity: suggestion · Pattern: B
Now:
```tex
beträgt
\SI{\val{s252-c2}}{\kelvin\centi\metre}, hier auf sechs signifikante Stellen angegeben, weil wir
$\Theta_\mathrm{V}$ auf vier Stellen brauchen.
```
Proposed:
```tex
beträgt
\SI{\val{s252-c2}}{\kelvin\centi\metre}; wir geben sie hier auf sechs signifikante Stellen an, weil wir
$\Theta_\mathrm{V}$ auf vier Stellen brauchen.
```
Reason: trailing participle after the value.

**F74** · Where: ch25_02.tex:277–278 · Severity: suggestion · Pattern: B
Now:
```tex
$q=1+\mathrm{e}^{-x}+\mathrm{e}^{-2x}+\cdots$, einer Summe, in der jeder Term das
$\mathrm{e}^{-x}$-Fache des vorigen ist.
```
Proposed:
```tex
$q=1+\mathrm{e}^{-x}+\mathrm{e}^{-2x}+\cdots$; in dieser Summe ist jeder Term das
$\mathrm{e}^{-x}$-Fache des vorigen.
```
Reason: ", einer Summe, in der" is a trailing apposition.

**F75** · Where: ch25_02.tex:288–292 · Severity: should-fix · Pattern: B
Now:
```tex
  q_\mathrm{V}=\frac{1}{1-\mathrm{e}^{-\Theta_\mathrm{V}/T}},
  \label{eq-ch25-par-vib}
\end{equation}
die Summe, die \ref{chl-ch13-pho-mean} für die mittlere Energie des Oszillators verwendet hat
(Gl.~\ref{eq-ch13-pho-mean}), jetzt mit einem Namen.
```
Proposed:
```tex
  q_\mathrm{V}=\frac{1}{1-\mathrm{e}^{-\Theta_\mathrm{V}/T}}.
  \label{eq-ch25-par-vib}
\end{equation}
Dieselbe Summe wurde in \ref{chl-ch13-pho-mean} für die mittlere Energie des Oszillators verwendet
(Gl.~\ref{eq-ch13-pho-mean}); jetzt hat sie einen Namen.
```
Reason: verbless apposition after a display, ending on the English tail "jetzt mit einem Namen".

**F76** · Where: ch25_02.tex:296–297 · Severity: suggestion · Pattern: B
Now:
```tex
also $q_\mathrm{V}\approx
T/\Theta_\mathrm{V}$, die Zahl der Stufen
```
Proposed:
```tex
also $q_\mathrm{V}\approx
T/\Theta_\mathrm{V}$. Das ist die Zahl der Stufen
```
Reason: trailing apposition with its own relative clause.

**F77** · Where: ch25_02.tex:311–313 · Severity: suggestion · Pattern: A
Now:
```tex
Das sind die beiden Zahlen des ersten Absatzes, und die Werte von $x$ sind die Verhältnisse
$h\nu/(k_\mathrm{B}T)$ von Tabelle~\ref{tab-ch15-osc-molecules}, hier mit mehr Stellen angegeben,
weil $q_\mathrm{V}$ auf vier Stellen gesucht ist.
```
Proposed:
```tex
Das sind die beiden Zahlen des ersten Absatzes. Die Werte von $x$ sind die Verhältnisse
$h\nu/(k_\mathrm{B}T)$ von Tabelle~\ref{tab-ch15-osc-molecules}; wir geben sie hier mit mehr Stellen an,
weil $q_\mathrm{V}$ auf vier Stellen gesucht ist.
```
Reason: ", und" chain with a trailing participle.

**F78** · Where: ch25_02.tex:326–328 · Severity: suggestion · Pattern: D
Now:
```tex
für (a) Stickstoff, $\Theta_\mathrm{V}=\SI{\val{s252-qe-n2-th}}{\kelvin}$, wo
  der Balken bei $v=1$ nur den Anteil $\val{s252-qe-n2-y-m}\times10^{\val{s252-qe-n2-y-e}}$ enthält
  und zu kurz ist, um ihn zu sehen, und (b) Iod, $\Theta_\mathrm{V}=\SI{\val{s252-qe-i2-th}}{\kelvin}$.
```
Proposed:
```tex
für (a) Stickstoff ($\Theta_\mathrm{V}=\SI{\val{s252-qe-n2-th}}{\kelvin}$), bei dem
  der Balken bei $v=1$ nur den Anteil $\val{s252-qe-n2-y-m}\times10^{\val{s252-qe-n2-y-e}}$ enthält
  und zu kurz ist, um sichtbar zu sein, und (b) Iod ($\Theta_\mathrm{V}=\SI{\val{s252-qe-i2-th}}{\kelvin}$).
```
Reason: "wo" after a formula; "zu kurz, um ihn zu sehen" lacks a subject for "sehen".

**F79** · Where: ch25_02.tex:333–334 · Severity: suggestion · Pattern: D
Now:
```tex
Derselbe Vergleich für sieben Moleküle, bei Raumtemperatur und in der Flamme von
Beispiel~\ref{ex-ch25-par-chlorine}, füllt Tabelle~\ref{tab-ch25-par-thetav}.
```
Proposed:
```tex
Tabelle~\ref{tab-ch25-par-thetav} zeigt denselben Vergleich für sieben Moleküle, bei Raumtemperatur und in der Flamme von
Beispiel~\ref{ex-ch25-par-chlorine}.
```
Reason: "füllt Tabelle" renders "fills Table".

**F80** · Where: ch25_02.tex:335–336 · Severity: suggestion · Pattern: A
Now:
```tex
das merklich über 1 liegt, von \val{s252-tab-f2-qr}
für Fluor bis \val{s252-tab-i2-qr} für Iod, und bei Chlor haben
```
Proposed:
```tex
das merklich über 1 liegt: von \val{s252-tab-f2-qr}
für Fluor bis \val{s252-tab-i2-qr} für Iod. Bei Chlor haben
```
Reason: a range apposition followed by ", und" with a new subject.

**F81** · Where: ch25_02.tex:342 · Severity: suggestion · Pattern: D
Now:
```tex
(Gl.~\ref{eq-ch22-vib-anh}), was bei hoher Temperatur ein wenig zu $q_\mathrm{V}$ hinzufügt.
```
Proposed:
```tex
(Gl.~\ref{eq-ch22-vib-anh}); das erhöht $q_\mathrm{V}$ bei hoher Temperatur ein wenig.
```
Reason: "was … zu $q$ hinzufügt" renders "which adds a little to $q$".

**F82** · Where: ch25_02.tex:379–382 · Severity: suggestion · Pattern: G
Now:
```tex
Für zwei Normalschwingungen mit den Faktoren $y_1$ und $y_2$ einer Stufe ergibt das
Ausmultiplizieren von $(1+y_1+y_1^2+\cdots)(1+y_2+y_2^2+\cdots)$ einen Term $y_1^{v_1}y_2^{v_2}$ für
jede Wahl der Niveaus $v_1$ und $v_2$ (die Abzählregel von
Abschnitt~\ref{sec-ch04-spontaneous}), und dieser Term ist der Boltzmann-Faktor dieser Wahl;
```
Proposed:
```tex
Multiplizieren wir für zwei Normalschwingungen mit den Faktoren $y_1$ und $y_2$ einer Stufe das Produkt
$(1+y_1+y_1^2+\cdots)(1+y_2+y_2^2+\cdots)$ aus, so erhalten wir einen Term $y_1^{v_1}y_2^{v_2}$ für
jede Wahl der Niveaus $v_1$ und $v_2$ (die Abzählregel von
Abschnitt~\ref{sec-ch04-spontaneous}). Dieser Term ist der Boltzmann-Faktor dieser Wahl;
```
Reason: nominalized operation as subject in a 60-word sentence (stil_de §3a).

**F83** · Where: ch25_02.tex:386–389 · Severity: should-fix · Pattern: A
Now:
```tex
Wasser hat \val{s252-h2o-n}
Normalschwingungen, und selbst die tiefste, die Deformationsschwingung mit ihrer gemessenen
Grundschwingung bei $\val{s252-h2o-bend}\ \mathrm{cm^{-1}}$, ergibt bei \SI{\val{s252-Troom}}{\kelvin}
nur einen Faktor von \val{s252-h2o-fbend}; Wasserdampf
```
Proposed:
```tex
Wasser hat \val{s252-h2o-n}
Normalschwingungen. Die tiefste ist die Deformationsschwingung mit ihrer gemessenen
Grundschwingung bei $\val{s252-h2o-bend}\ \mathrm{cm^{-1}}$; selbst sie ergibt bei \SI{\val{s252-Troom}}{\kelvin}
nur einen Faktor von \val{s252-h2o-fbend}. Wasserdampf
```
Reason: ", und" chain with a 12-word apposition between subject and verb, then a semicolon clause: 60 words.

### ch25_02_practice.tex

**F84** · Where: ch25_02_practice.tex:6–8 · Severity: suggestion · Pattern: B
Now:
```tex
(a) Berechnen Sie
$q_\mathrm{E}$ und den Anteil der Atome im oberen Niveau, in Prozent, in der Flamme von
Beispiel~\ref{ex-ch25-par-chlorine}, bei \SI{\val{s252-Tflame}}{\kelvin}.
```
Proposed:
```tex
(a) Berechnen Sie
$q_\mathrm{E}$ und den prozentualen Anteil der Atome im oberen Niveau in der Flamme von
Beispiel~\ref{ex-ch25-par-chlorine} bei \SI{\val{s252-Tflame}}{\kelvin}.
```
Reason: three comma tails in a row.

**F85** · Where: ch25_02_practice.tex:26–28 · Severity: suggestion · Pattern: B
Now:
```tex
(c) Wie groß sind $q_\mathrm{V}$ und der Anteil der
$\mathrm{O_2}$-Moleküle in $v=0$, in Prozent, in der Flamme von Beispiel~\ref{ex-ch25-par-chlorine},
bei \SI{\val{s252-Tflame}}{\kelvin}?
```
Proposed:
```tex
(c) Wie groß sind $q_\mathrm{V}$ und der prozentuale Anteil der
$\mathrm{O_2}$-Moleküle in $v=0$ in der Flamme von Beispiel~\ref{ex-ch25-par-chlorine}
bei \SI{\val{s252-Tflame}}{\kelvin}?
```
Reason: as F84.

**F86** · Where: ch25_02_practice.tex:51–53 · Severity: suggestion · Pattern: B
Now:
```tex
auf einem Flachbrenner,
\val{s252-flame-lo}--\SI{\val{s252-flame-hi}}{\kelvin}, und mit der für dieselbe Mischung berechneten
adiabatischen Flammentemperatur, \SI{\val{s252-flame-ad}}{\kelvin}.
```
Proposed:
```tex
auf einem Flachbrenner
(\val{s252-flame-lo}--\SI{\val{s252-flame-hi}}{\kelvin}) und mit der für dieselbe Mischung berechneten
adiabatischen Flammentemperatur von \SI{\val{s252-flame-ad}}{\kelvin}.
```
Reason: §3c: two values as comma appositions.

### ch25_02_solutions.tex

**F87** · Where: ch25_02_solutions.tex:121–122 · Severity: suggestion · Pattern: D
Now:
```tex
Das Ergebnis liegt im Bereich der gemessenen
Flachflammen, \val{s252-flame-lo}--\SI{\val{s252-flame-hi}}{\kelvin}, und unter
```
Proposed:
```tex
Das Ergebnis liegt im Bereich der an
Flachflammen gemessenen Temperaturen (\val{s252-flame-lo}--\SI{\val{s252-flame-hi}}{\kelvin}) und unter
```
Reason: "gemessene Flachflammen" says the flames were measured, not their temperatures.

### ch25_03.tex

**F88** · Where: ch25_03.tex:9–10 · Severity: suggestion · Pattern: B
Now:
```tex
Translationszustände erreichen, die Zustände eines Teilchens in einem dreidimensionalen Kasten dieser
Größe (Abschnitt~\ref{sec-ch15-box}).
```
Proposed:
```tex
Translationszustände erreichen; das sind die Zustände eines Teilchens in einem dreidimensionalen Kasten dieser
Größe (Abschnitt~\ref{sec-ch15-box}).
```
Reason: trailing apposition after the verb.

**F89** · Where: ch25_03.tex:13–15 · Severity: suggestion · Pattern: A
Now:
```tex
Diese kleine Zahl erklärt zu einem großen
Teil, warum Abschnitt~\ref{sec-ch04-entropy} Helium und Wasserstoff weit unterhalb der Troutonschen
Regel fand, und sie folgt aus der „Quantengröße“ eines kalten, leichten Atoms.
```
Proposed:
```tex
Diese kleine Zahl erklärt zu einem großen
Teil, warum Abschnitt~\ref{sec-ch04-entropy} Helium und Wasserstoff weit unterhalb der Troutonschen
Regel fand. Sie folgt aus der „Quantengröße“ eines kalten, leichten Atoms.
```
Reason: after "warum …, und sie" the reader takes "sie" into the "warum" clause.

**F90** · Where: ch25_03.tex:17–18 · Severity: should-fix · Pattern: C
Now:
```tex
Beide Zahlen sind Summen über Energieniveaus, die für ein Molekül, das sich durch einen Liter bewegt
oder bei Raumtemperatur rotiert, so dicht liegen, dass die Summen zu Integralen werden.
```
Proposed:
```tex
Beide Zahlen sind Summen über Energieniveaus. Für ein Molekül, das sich durch einen Liter bewegt
oder bei Raumtemperatur rotiert, liegen diese Niveaus so dicht, dass die Summen zu Integralen werden.
```
Reason: nested "die für ein Molekül, das …" with the verb of the outer clause 17 words later.

**F91** · Where: ch25_03.tex:33–34 · Severity: suggestion · Pattern: B
Now:
```tex
Da die Exponentialfunktion einer Summe ein Produkt
ist, $\mathrm{e}^{-(a+b)}=\mathrm{e}^{-a}\mathrm{e}^{-b}$, zerfällt
```
Proposed:
```tex
Da die Exponentialfunktion einer Summe ein Produkt
ist ($\mathrm{e}^{-(a+b)}=\mathrm{e}^{-a}\mathrm{e}^{-b}$), zerfällt
```
Reason: the formula sits between the subordinate clause and the main verb.

**F92** · Where: ch25_03.tex:50–51 · Severity: suggestion · Pattern: F
Now:
```tex
wie die
beiden Rotationskonstanten der beiden Schwingungsniveaus
```
Proposed:
```tex
wie die
Rotationskonstanten der beiden Schwingungsniveaus
```
Reason: "beiden … beiden".

**F93** · Where: ch25_03.tex:86–89 · Severity: suggestion · Pattern: B
Now:
```tex
Ihre
Fläche über der ganzen Achse, angegeben in Abschnitt~\ref{sec-ch14-born}, ist $w(2\pi)^{1/2}$, also
$(\pi/a)^{1/2}$, da $w^2=1/(2a)$ ist, und der Teil von 0 bis $\infty$ ist die Hälfte davon, weil die
Glocke symmetrisch zu $n=0$ ist.
```
Proposed:
```tex
Ihre
Fläche über der ganzen Achse ist nach Abschnitt~\ref{sec-ch14-born} gleich $w(2\pi)^{1/2}$, also
$(\pi/a)^{1/2}$, da $w^2=1/(2a)$ ist. Der Teil von 0 bis $\infty$ ist die Hälfte davon, weil die
Glocke symmetrisch zu $n=0$ ist.
```
Reason: participle insertion between subject and verb, then an ", und" chain.

**F94** · Where: ch25_03.tex:111–114 · Severity: suggestion · Pattern: B
Now:
```tex
Das tiefste Niveau,
$n=1$ in jeder Richtung, liegt bei $3h^2/(8mL^2)$; den Nullpunkt dorthin zu verschieben, würde
$q_\mathrm{T}$ mit $\mathrm{e}^{3a}$ multiplizieren, einem Faktor, der sich für Stickstoff in einem
Liter um $\val{s253-zero-m}\times10^{\val{s253-zero-e}}$ von 1 unterscheidet.
```
Proposed:
```tex
Das tiefste Niveau
($n=1$ in jeder Richtung) liegt bei $3h^2/(8mL^2)$. Verschöben wir den Nullpunkt dorthin, so würde
$q_\mathrm{T}$ mit $\mathrm{e}^{3a}$ multipliziert. Dieser Faktor unterscheidet sich für Stickstoff in einem
Liter um $\val{s253-zero-m}\times10^{\val{s253-zero-e}}$ von 1.
```
Reason: ", einem Faktor, der" is the trailing apposition of the role file.

**F95** · Where: ch25_03.tex:122–124 · Severity: suggestion · Pattern: A
Now:
```tex
ob die Bewegung klassisch
ist, hängt davon ab, wie $\Lambda^3$ im Vergleich zu dem Volumen ausfällt, das jedes Molekül für sich
hat, und das ist der Test des nächsten Unterabschnitts.
```
Proposed:
```tex
ob die Bewegung klassisch
ist, hängt davon ab, wie groß $\Lambda^3$ gegenüber dem Volumen ist, über das jedes Molekül für sich
verfügt. Diesen Test führt der nächste Unterabschnitt aus.
```
Reason: ", und das ist" tail; "wie … im Vergleich … ausfällt" renders "how … compares".

**F96** · Where: ch25_03.tex:140–141 · Severity: suggestion · Pattern: C
Now:
```tex
Für Stickstoff in Raumluft
beträgt sie mehrere Millionen (Beispiel~\ref{ex-ch25-trr-nitrogen}), Stickstoff bewegt sich also wie
```
Proposed:
```tex
Für Stickstoff in Raumluft
beträgt diese Zahl mehrere Millionen (Beispiel~\ref{ex-ch25-trr-nitrogen}); Stickstoff bewegt sich also wie
```
Reason: after the display the nearest feminine noun for "sie" is "Kantenlänge"; comma splice.

**F97** · Where: ch25_03.tex:155–159 · Severity: should-fix · Pattern: B
Now:
```tex
Wasserstoff hat an seinem Siedepunkt, \SI{\val{s253-tb-h2}}{\kelvin}, eine thermische Wellenlänge
von \SI{\val{s253-h2-lam}}{\pico\metre} und etwa \val{s253-h2-ratio} Translationszustände pro
Molekül, mehr als Helium, aber immer noch wenige gegenüber den
$\val{s253-n2b-ratio-m}\times10^{\val{s253-n2b-ratio-e}}$ von Stickstoff an seinem eigenen
Siedepunkt, \SI{\val{s253-tb-n2}}{\kelvin}.
```
Proposed:
```tex
Wasserstoff hat an seinem Siedepunkt von \SI{\val{s253-tb-h2}}{\kelvin} eine thermische Wellenlänge
von \SI{\val{s253-h2-lam}}{\pico\metre} und etwa \val{s253-h2-ratio} Translationszustände pro
Molekül. Das sind mehr als bei Helium, aber immer noch wenige gegenüber den
$\val{s253-n2b-ratio-m}\times10^{\val{s253-n2b-ratio-e}}$ von Stickstoff an seinem eigenen
Siedepunkt von \SI{\val{s253-tb-n2}}{\kelvin}.
```
Reason: two value appositions and a 20-word verbless tail.

**F98** · Where: ch25_03.tex:159–161 · Severity: should-fix · Pattern: C
Now:
```tex
Diese Zahlen lösen das Versprechen von
Abschnitt~\ref{sec-ch04-entropy} ein, der die leichten Moleküle, die bei wenigen Kelvin sieden, als
Sonderfall zurückgestellt hatte.
```
Proposed:
```tex
Diese Zahlen lösen ein Versprechen von
Abschnitt~\ref{sec-ch04-entropy} ein: Dort waren die leichten Moleküle, die bei wenigen Kelvin sieden, als
Sonderfall zurückgestellt worden.
```
Reason: "der die …, die" nests two relative clauses; "der" first seems to refer to "das Versprechen".

**F99** · Where: ch25_03.tex:165–167 · Severity: should-fix · Pattern: C
Now:
```tex
beim selben Druck ein Faktor von \val{s253-tr-vol}; Abschnitt~\ref{sec-ch04-entropy}
hat Stickstoff für diesen Effekt korrigiert, indem dort sein Dampf auf das molare Volumen von
Benzoldampf expandiert wurde, und eine entsprechende Korrektur würde ihn für Helium beseitigen.
```
Proposed:
```tex
beim selben Druck ein Faktor von \val{s253-tr-vol}. Abschnitt~\ref{sec-ch04-entropy}
hat Stickstoff für diesen Effekt korrigiert, indem dort sein Dampf auf das molare Volumen von
Benzoldampf expandiert wurde; eine entsprechende Korrektur würde den Effekt für Helium beseitigen.
```
Reason: "ihn" can be the effect, nitrogen or the vapor; the sentence chains three clauses.

**F100** · Where: ch25_03.tex:221–223 · Severity: suggestion · Pattern: F
Now:
```tex
(die Summe ungerader Zahlen von
Abschnitt~\ref{sec-ch17-orbitals}), was für $J$ nahe $(T/\Theta_\mathrm{R})^{1/2}$ nahe bei
$T/\Theta_\mathrm{R}$ liegt.
```
Proposed:
```tex
(die Summe ungerader Zahlen von
Abschnitt~\ref{sec-ch17-orbitals}); für $J$ nahe $(T/\Theta_\mathrm{R})^{1/2}$ liegt das ungefähr bei
$T/\Theta_\mathrm{R}$.
```
Reason: "nahe … nahe bei" and a "was" tail.

**F101** · Where: ch25_03.tex:239–240 · Severity: suggestion · Pattern: B
Now:
```tex
Teilen wir
jede durch $q_\mathrm{R}$, die Summe aller, so werden daraus Anteile
```
Proposed:
```tex
Teilen wir
jede Besetzung durch die Summe $q_\mathrm{R}$ aller Besetzungen, so werden daraus Anteile
```
Reason: elliptic "jede" and "die Summe aller" as apposition.

**F102** · Where: ch25_03.tex:255–257 · Severity: should-fix · Pattern: C
Now:
```tex
Gleiche Kerne lassen
nur die Produkte aus einer Rotations- und einer Kernspinwellenfunktion zu, die die Symmetrie haben,
die ihre Vertauschung verlangt.
```
Proposed:
```tex
Die Vertauschung gleicher Kerne
verlangt eine bestimmte Symmetrie; erlaubt sind nur die Produkte aus einer Rotations- und einer Kernspinwellenfunktion,
die diese Symmetrie haben.
```
Reason: "die die Symmetrie haben, die ihre Vertauschung verlangt": the second "die" reads as subject or object.

**F103** · Where: ch25_03.tex:284–285 · Severity: suggestion · Pattern: B
Now:
```tex
Ein nichtlineares Molekül rotiert um drei Achsen, mit einer Rotationskonstanten für jede,
$\tilde{A}$, $\tilde{B}$ und $\tilde{C}$.
```
Proposed:
```tex
Ein nichtlineares Molekül rotiert um drei Achsen mit den Rotationskonstanten
$\tilde{A}$, $\tilde{B}$ und $\tilde{C}$, je einer pro Achse.
```
Reason: §3c: the symbols trail after "jede".

**F104** · Where: ch25_03.tex:288–291 · Severity: suggestion · Pattern: B
Now:
```tex
  &\quad\times\frac{1}{(\tilde{A}\tilde{B}\tilde{C})^{1/2}},
  \label{eq-ch25-trr-qrnl}
\end{eqchain}
ein Ergebnis, das wir ohne Herleitung angeben.
```
Proposed:
```tex
  &\quad\times\frac{1}{(\tilde{A}\tilde{B}\tilde{C})^{1/2}}.
  \label{eq-ch25-trr-qrnl}
\end{eqchain}
Dieses Ergebnis geben wir ohne Herleitung an.
```
Reason: ", ein Ergebnis, das" after a display.

**F105** · Where: ch25_03.tex:320–324 · Severity: should-fix · Pattern: B
Now:
```tex
Bei \SI{\val{s253-T}}{\kelvin}, nur dem
  \val{s253-h2-tt}-Fachen von $\Theta_\mathrm{R}$ des Wasserstoffs, ergibt die Summe über seine
  Niveaus mit ihren Spingewichten, geteilt durch die vier Kernspinzustände, den Wert
  \val{s253-h2-qrex}, \val{s253-h2-pct}\,\% über der Hochtemperaturform
  (Abbildung~\ref{fig-ch25-trr-qr}).
```
Proposed:
```tex
Für Wasserstoff ist \SI{\val{s253-T}}{\kelvin} nur das
  \val{s253-h2-tt}-Fache von $\Theta_\mathrm{R}$. Die Summe über seine
  Niveaus mit ihren Spingewichten, geteilt durch die vier Kernspinzustände, ergibt dort den Wert
  \val{s253-h2-qrex}; er liegt \val{s253-h2-pct}\,\% über der Hochtemperaturform
  (Abbildung~\ref{fig-ch25-trr-qr}).
```
Reason: dative apposition before the verb, a participle insertion and a trailing value apposition in one table note.

**F106** · Where: ch25_03.tex:395–397 · Severity: suggestion · Pattern: B
Now:
```tex
des Anteils
$(2J+1)\mathrm{e}^{-J(J+1)\Theta_\mathrm{R}/T}/q_\mathrm{R}$, zwei Gewichte, deren Mittel $1/\sigma$
ist.
```
Proposed:
```tex
des Anteils
$(2J+1)\mathrm{e}^{-J(J+1)\Theta_\mathrm{R}/T}/q_\mathrm{R}$; das Mittel dieser beiden Gewichte ist $1/\sigma$.
```
Reason: ", zwei Gewichte, deren" is a trailing apposition.

**F107** · Where: ch25_03.tex:404–405 · Severity: should-fix · Pattern: C
Now:
```tex
wie Elektronen
(Abschnitt~\ref{sec-ch18-pauli}), die Wellenfunktion von $\mathrm{H_2}$ muss also das Vorzeichen
```
Proposed:
```tex
wie Elektronen
(Abschnitt~\ref{sec-ch18-pauli}). Die Wellenfunktion von $\mathrm{H_2}$ muss also das Vorzeichen
```
Reason: after "Elektronen (…)," the "die" reads first as a relative pronoun; comma splice.

**F108** · Where: ch25_03.tex:408–409 · Severity: suggestion · Pattern: B
Now:
```tex
und ungerade Niveaus mit den
drei symmetrischen, den Zahlen von Abschnitt~\ref{sec-ch18-pauli}.
```
Proposed:
```tex
und ungerade Niveaus mit den
drei symmetrischen; diese Zahlen kennen wir aus Abschnitt~\ref{sec-ch18-pauli}.
```
Reason: dative apposition "den Zahlen" can be read as a third partner of "paaren".

**F109** · Where: ch25_03.tex:410–411 · Severity: suggestion · Pattern: D
Now:
```tex
hat
Abschnitt~\ref{sec-ch22-bands} ausgearbeitet.
```
Proposed:
```tex
hat
Abschnitt~\ref{sec-ch22-bands} behandelt.
```
Reason: "ausgearbeitet" renders "worked out" (as Ch. 10, F13).

**F110** · Where: ch25_03.tex:425–426 · Severity: suggestion · Pattern: B
Now:
```tex
nähert sich dem Verhältnis der Spinzustände, \val{s253-ratio-hi}, also einem
Para-Anteil
```
Proposed:
```tex
nähert sich dem Verhältnis \val{s253-ratio-hi} der Spinzustände, also einem
Para-Anteil
```
Reason: §3c: the value names the ratio.

**F111** · Where: ch25_03.tex:447 · Severity: suggestion · Pattern: C
Now:
```tex
und sie koppeln wahrscheinlich nur schwach an die Kernspins.
```
Proposed:
```tex
und an die Kernspins koppeln diese Kräfte wahrscheinlich nur schwach.
```
Reason: "sie" can point to the forces or to the positions of the nuclei.

**F112** · Where: ch25_03.tex:461–464 · Severity: should-fix · Pattern: C
Now:
```tex
Die gemessene Geschwindigkeitskonstante der unkatalysierten
Umwandlung ergibt eine anfängliche Umwandlung von etwa \val{s253-ip-rate}\,\% der Moleküle in der
Flüssigkeit pro Stunde, die nach unserer Abschätzung etwa \val{s253-ip-boil}\,\% der Flüssigkeit pro
Stunde verdampfen ließe.
```
Proposed:
```tex
Nach der gemessenen Geschwindigkeitskonstante der unkatalysierten
Umwandlung wandeln sich anfangs etwa \val{s253-ip-rate}\,\% der Moleküle in der
Flüssigkeit pro Stunde um. Nach unserer Abschätzung ließe das etwa \val{s253-ip-boil}\,\% der Flüssigkeit pro
Stunde verdampfen.
```
Reason: "die" can point to the conversion or to the liquid; "Umwandlung" twice in one clause.

### ch25_03_practice.tex

**F113** · Where: ch25_03_practice.tex:4–5 · Severity: suggestion · Pattern: B
Now:
```tex
bei Körpertemperatur, \SI{\val{s253-p1-Tc}}{\celsius},
die thermische
```
Proposed:
```tex
bei einer Körpertemperatur von \SI{\val{s253-p1-Tc}}{\celsius}
die thermische
```
Reason: comma apposition of a value.

**F114** · Where: ch25_03_practice.tex:8–11 · Severity: should-fix · Pattern: B
Now:
```tex
Vergleichen Sie jede mit dem
Bohrschen Radius, \SI{\val{s253-p1-a0}}{\pico\metre}, einem Maß für die Größe eines Atoms, und die des
Proteins mit der Länge einer \textit{E.~coli}-Zelle, \val{s253-p1-ec-lo} bis
\SI{\val{s253-p1-ec-hi}}{\micro\metre}.
```
Proposed:
```tex
Vergleichen Sie jede mit dem
Bohrschen Radius von \SI{\val{s253-p1-a0}}{\pico\metre} als Maß für die Größe eines Atoms, und die des
Proteins mit der Länge einer \textit{E.~coli}-Zelle von \val{s253-p1-ec-lo} bis
\SI{\val{s253-p1-ec-hi}}{\micro\metre}.
```
Reason: three appositions; "und die des Proteins" then seems to continue the apposition chain.

**F115** · Where: ch25_03_practice.tex:13–15 · Severity: suggestion · Pattern: B
Now:
```tex
Eine Glühlampe ist mit Argon der molaren Masse
\SI{\val{s253-p2-M}}{\gram\per\mole} gefüllt, bei \SI{\val{s253-p2-p}}{\bar} und
\SI{\val{s253-p2-T1}}{\kelvin} (für diese Aufgabe gewählte Werte).
```
Proposed:
```tex
Eine Glühlampe ist bei \SI{\val{s253-p2-p}}{\bar} und
\SI{\val{s253-p2-T1}}{\kelvin} mit Argon der molaren Masse \SI{\val{s253-p2-M}}{\gram\per\mole} gefüllt
(für diese Aufgabe gewählte Werte).
```
Reason: the conditions trail after the verb.

**F116** · Where: ch25_03_practice.tex:37–38 · Severity: suggestion · Pattern: C
Now:
```tex
Das Gas tritt als Normalwasserstoff in diese Stufe ein, mit dem
Stoffmengenanteil \val{s253-ip-xo} an Orthowasserstoff, den es bei Raumtemperatur hatte.
```
Proposed:
```tex
Das Gas tritt als Normalwasserstoff in diese Stufe ein; es hat noch
wie bei Raumtemperatur den Stoffmengenanteil \val{s253-ip-xo} an Orthowasserstoff.
```
Reason: "mit"-tail after the verb particle; "den" can point to "Stoffmengenanteil" or "Orthowasserstoff".

### ch25_03_solutions.tex

**F117** · Where: ch25_03_solutions.tex:17–19 · Severity: suggestion · Pattern: A
Now:
```tex
Die eines Heliumatoms ist etwas kleiner als ein Atom, und das spielt nur eine Rolle, wo Atome
dicht gepackt und kalt sind, wie in flüssigem Helium bei \SI{\val{s253-tb-he}}{\kelvin}, wo
$\Lambda$ gleich \SI{\val{s253-qk-lam-3f}}{\pico\metre} ist.
```
Proposed:
```tex
Die eines Heliumatoms ist etwas kleiner als ein Atom. Das spielt nur eine Rolle, wo Atome
dicht gepackt und kalt sind, etwa in flüssigem Helium bei \SI{\val{s253-tb-he}}{\kelvin}; dort ist
$\Lambda$ gleich \SI{\val{s253-qk-lam-3f}}{\pico\metre}.
```
Reason: ", und … wo …, wie …, wo" chain.

### ch25_04.tex

**F118** · Where: ch25_04.tex:13–15 · Severity: should-fix · Pattern: B
Now:
```tex
Eine Rechnung, die die Moleküle frei zwischen all ihren
Rotationsniveaus wechseln lässt, sagt stattdessen ein scharfes Maximum voraus, $\val{s254-h2-eqCpk}R$
im Rotationsanteil nahe \SI{\val{s254-h2-eqTpk}}{\kelvin}, das die Messungen nicht zeigten.
```
Proposed:
```tex
Eine Rechnung, in der die Moleküle frei zwischen all ihren
Rotationsniveaus wechseln, sagt stattdessen im Rotationsanteil ein scharfes Maximum von $\val{s254-h2-eqCpk}R$
nahe \SI{\val{s254-h2-eqTpk}}{\kelvin} voraus. Die Messungen zeigten kein solches Maximum.
```
Reason: "die die", the value after "voraus", then a relative clause on the apposition.

**F119** · Where: ch25_04.tex:19–20 · Severity: should-fix · Pattern: A
Now:
```tex
der beiden Formen des Wasserstoffs, Ortho und
Para, und berechnete und gemessene Wärmekapazitäten stimmen seitdem überein.
```
Proposed:
```tex
der beiden Formen des Wasserstoffs, Ortho und
Para. Seitdem stimmen berechnete und gemessene Wärmekapazitäten überein.
```
Reason: "und berechnete" first reads as a second verb of Dennison ("lieferte … und berechnete").

**F120** · Where: ch25_04.tex:22–23 · Severity: suggestion · Pattern: B
Now:
```tex
und die
Wärmekapazität ist eine zweite Ableitung, gebildet Bewegung für Bewegung.
```
Proposed:
```tex
und die
Wärmekapazität ist eine zweite Ableitung, die wir Bewegung für Bewegung bilden.
```
Reason: trailing participle in English order.

**F121** · Where: ch25_04.tex:30–32 · Severity: suggestion · Pattern: E
Now:
```tex
Ein Molekül im thermischen Gleichgewicht ist mit der Wahrscheinlichkeit
$N_i/N=g_i\mathrm{e}^{-\beta\varepsilon_i}/q$ von Abschnitt~\ref{sec-ch25-partition} im Niveau $i$,
das die Energie $\varepsilon_i$ und die Entartung $g_i$ hat.
```
Proposed:
```tex
Die Wahrscheinlichkeit, ein Molekül im thermischen Gleichgewicht im Niveau $i$ mit der Energie
$\varepsilon_i$ und der Entartung $g_i$ anzutreffen, ist $N_i/N=g_i\mathrm{e}^{-\beta\varepsilon_i}/q$
(Abschnitt~\ref{sec-ch25-partition}).
```
Reason: the formula splits "ist … im Niveau"; termbase G: "Wahrscheinlichkeit, … anzutreffen".

**F122** · Where: ch25_04.tex:63–64 · Severity: suggestion · Pattern: C
Now:
```tex
Ihr Nullpunkt ist der der Niveaus, das Grundniveau von
Abschnitt~\ref{sec-ch25-partition}.
```
Proposed:
```tex
Ihr Nullpunkt ist derselbe wie bei den Niveaus, also das Grundniveau von
Abschnitt~\ref{sec-ch25-partition}.
```
Reason: "der der Niveaus" stumbles.

**F123** · Where: ch25_04.tex:70–72 · Severity: suggestion · Pattern: E
Now:
```tex
Wie stark $q$ dabei relativ schrumpft, ist daher
die Energie der Niveaus, die zu $q$ beitragen, jede gewichtet mit dem Anteil der Moleküle, der auf
ihr Niveau entfällt.
```
Proposed:
```tex
Wie stark $q$ dabei relativ schrumpft, ist daher
die Energie der Niveaus, die zu $q$ beitragen, wobei jedes Niveau mit seinem Anteil an den Molekülen
gewichtet wird.
```
Reason: "jede gewichtet" has no plural noun to refer to.

**F124** · Where: ch25_04.tex:112–113 · Severity: suggestion · Pattern: D
Now:
```tex
Die Regel des
Mathe-Hinweises braucht dann die Ableitung von $1-\mathrm{e}^{-\beta h\nu}$, und diese ist
```
Proposed:
```tex
Für die Regel des
Mathe-Hinweises brauchen wir dann die Ableitung von $1-\mathrm{e}^{-\beta h\nu}$, und diese ist
```
Reason: "die Regel braucht" renders "the rule needs".

**F125** · Where: ch25_04.tex:115–116 · Severity: suggestion · Pattern: G
Now:
```tex
Teilen durch $1-\mathrm{e}^{-\beta h\nu}$ und, im letzten Schritt,
Erweitern von Zähler und Nenner mit $\mathrm{e}^{\beta h\nu}$ ergibt
```
Proposed:
```tex
Wir teilen durch $1-\mathrm{e}^{-\beta h\nu}$ und erweitern im letzten Schritt
Zähler und Nenner mit $\mathrm{e}^{\beta h\nu}$; das ergibt
```
Reason: two nominalized operations as subject (stil_de §3a).

**F126** · Where: ch25_04.tex:123–124 · Severity: suggestion · Pattern: B
Now:
```tex
die Plancksche mittlere Energie eines Oszillators,
Gl.~\ref{eq-ch13-pho-mean}, die Abschnitt~\ref{sec-ch13-photons} angegeben hat.
```
Proposed:
```tex
die Plancksche mittlere Energie eines Oszillators aus
Abschnitt~\ref{sec-ch13-photons} (Gl.~\ref{eq-ch13-pho-mean}).
```
Reason: equation reference as apposition, then "die" that can point to the energy or the equation.

**F127** · Where: ch25_04.tex:126 · Severity: suggestion · Pattern: E
Now:
```tex
Hier wurde die Reihe einmal summiert, innerhalb von $q_\mathrm{V}$, und
```
Proposed:
```tex
Hier wurde die Reihe einmal innerhalb von $q_\mathrm{V}$ summiert, und
```
Reason: the place trails after the participle.

**F128** · Where: ch25_04.tex:136–138 · Severity: suggestion · Pattern: D
Now:
```tex
so trägt jeder Term in
ihrer Energie, der mit dem Quadrat einer Geschwindigkeit oder einer Auslenkung wächst, die mittlere
Energie $\frac{1}{2}k_\mathrm{B}T$.
```
Proposed:
```tex
so entfällt auf jeden Term in
ihrer Energie, der mit dem Quadrat einer Geschwindigkeit oder einer Auslenkung wächst, die mittlere
Energie $\frac{1}{2}k_\mathrm{B}T$.
```
Reason: "trägt … die mittlere Energie" renders "carries"; German reads it as "carries (bears)".

**F129** · Where: ch25_04.tex:175–176 · Severity: should-fix · Pattern: C
Now:
```tex
(Abschnitt~\ref{sec-ch15-oscillator}), die $q_\mathrm{V}$ weglässt, weil es die Energie vom tiefsten
Niveau aus zählt.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch15-oscillator}). In $q_\mathrm{V}$ fehlt sie, weil $q_\mathrm{V}$ die Energie vom tiefsten
Niveau aus zählt.
```
Reason: "die $q_\mathrm{V}$ weglässt" reads as subject or object (pronoun rule).

**F130** · Where: ch25_04.tex:237–239 · Severity: suggestion · Pattern: C
Now:
```tex
Für Stickstoff, dessen erstes angeregtes elektronisches Niveau weit außer
Reichweite liegt, sodass $q_\mathrm{E}=1$ ist (Abschnitt~\ref{sec-ch25-partition}), trägt die
elektronische Anregung nichts bei.
```
Proposed:
```tex
Das erste angeregte elektronische Niveau von Stickstoff liegt weit außer
Reichweite, sodass $q_\mathrm{E}=1$ ist (Abschnitt~\ref{sec-ch25-partition}); die
elektronische Anregung trägt also nichts bei.
```
Reason: relative and "sodass" clause stacked before the main verb.

**F131** · Where: ch25_04.tex:245–248 · Severity: suggestion · Pattern: B
Now:
```tex
Stickstoff ist
unterhalb seines Siedepunkts, \SI{\val{s254-n2-Tb}}{\kelvin}, flüssig oder fest; der Rotationsanstieg
in der Abbildung ist also eine Eigenschaft des Modells, keine Beobachtung. Wasserstoff, am Ende dieses
Abschnitts, zeigt einen echten.
```
Proposed:
```tex
Stickstoff ist
unterhalb seines Siedepunkts von \SI{\val{s254-n2-Tb}}{\kelvin} flüssig oder fest; der Rotationsanstieg
in der Abbildung ist also eine Eigenschaft des Modells, keine Beobachtung. Einen echten zeigt Wasserstoff am Ende dieses
Abschnitts.
```
Reason: two comma appositions; "Wasserstoff, am Ende dieses Abschnitts," reads as a location of hydrogen.

**F132** · Where: ch25_04.tex:253–254 · Severity: suggestion · Pattern: A
Now:
```tex
als auf einer harmonischen Leiter, und das Gas nimmt mehr
Energie auf; die Kopplung von Rotation und Schwingung fügt ein wenig hinzu.
```
Proposed:
```tex
als auf einer harmonischen Leiter. Dadurch nimmt das Gas mehr
Energie auf; die Kopplung von Rotation und Schwingung trägt ein wenig dazu bei.
```
Reason: after "sodass …, und das Gas" the reader stays in the "sodass" clause; "fügt hinzu" renders "adds".

**F133** · Where: ch25_04.tex:296–299 · Severity: should-fix · Pattern: B
Now:
```tex
weil seine Deformationsschwingung, ein
entartetes Paar von Normalschwingungen (Abschnitt~\ref{sec-ch22-normalmodes}), eine niedrige
Grundschwingung hat, \SI{\val{s254-yt-nub}}{\per\centi\metre}. Ihre charakteristische Temperatur,
\SI{\val{s254-yt-thb}}{\kelvin}, ist
```
Proposed:
```tex
weil seine Deformationsschwingung, ein
entartetes Paar von Normalschwingungen (Abschnitt~\ref{sec-ch22-normalmodes}), eine niedrige
Grundschwingung von \SI{\val{s254-yt-nub}}{\per\centi\metre} hat. Ihre charakteristische Temperatur von
\SI{\val{s254-yt-thb}}{\kelvin} ist
```
Reason: P4: the wavenumber stands after the verb instead of at "Grundschwingung".

**F134** · Where: ch25_04.tex:308–310 · Severity: suggestion · Pattern: B
Now:
```tex
und wie verhält sie sich zu den tabellierten Werten von $C_{p,\mathrm{m}}$,
\SI{\val{s254-ex-a-cp}}{\joule\per\kelvin\per\mole} und
\SI{\val{s254-ex-b-cp}}{\joule\per\kelvin\per\mole}?
```
Proposed:
```tex
und wie verhält sie sich zu den tabellierten Werten
\SI{\val{s254-ex-a-cp}}{\joule\per\kelvin\per\mole} und
\SI{\val{s254-ex-b-cp}}{\joule\per\kelvin\per\mole} von $C_{p,\mathrm{m}}$?
```
Reason: §3c: the values name "den tabellierten Werten".

**F135** · Where: ch25_04.tex:366–368 · Severity: suggestion · Pattern: B
Now:
```tex
Das ist die Einsteinsche Wärmekapazität, Gl.~\ref{eq-ch13-dis-einstein},
deren Einstein-Temperatur $\Theta_\mathrm{E}$ die Rolle von $\Theta_\mathrm{V}$ für einen Oszillator
spielt.
```
Proposed:
```tex
Das ist die Einsteinsche Wärmekapazität von Gl.~\ref{eq-ch13-dis-einstein};
in ihr spielt die Einstein-Temperatur $\Theta_\mathrm{E}$ dieselbe Rolle wie $\Theta_\mathrm{V}$ für einen Oszillator.
```
Reason: "deren" after an equation reference can point to the equation or to the heat capacity.

**F136** · Where: ch25_04.tex:368 · Severity: suggestion · Pattern: B
Now:
```tex
Beide erreichen ihre klassischen Werte, $R$ pro Schwingung, erst, wenn
```
Proposed:
```tex
Beide erreichen ihre klassischen Werte ($R$ pro Schwingung) erst, wenn
```
Reason: the comma apposition separates "Werte" from "erst".

**F137** · Where: ch25_04.tex:377–379 · Severity: suggestion · Pattern: E
Now:
```tex
geht vom starren
Rotor und vom harmonischen Oszillator aus und fügt Korrekturen für die Anharmonizität, für die Dehnung
der rotierenden Bindung und für die Kopplung von Rotation und Schwingung hinzu.
```
Proposed:
```tex
geht vom starren
Rotor und vom harmonischen Oszillator aus; hinzu kommen Korrekturen für die Anharmonizität, für die Dehnung
der rotierenden Bindung und für die Kopplung von Rotation und Schwingung.
```
Reason: "fügt … hinzu" spans a 20-word list.

**F138** · Where: ch25_04.tex:380–381 · Severity: suggestion · Pattern: F
Now:
```tex
beurteilte eine Zusammenstellung des \engl{National Bureau of Standards} von 1948 die berechneten
Wärmekapazitäten als zuverlässiger als die bei hoher Temperatur gemessenen.
```
Proposed:
```tex
hielt eine Zusammenstellung des \engl{National Bureau of Standards} von 1948 die berechneten
Wärmekapazitäten für zuverlässiger als die bei hoher Temperatur gemessenen.
```
Reason: "als zuverlässiger als".

**F139** · Where: ch25_04.tex:390–393 · Severity: should-fix · Pattern: B
Now:
```tex
Sein Grundniveau hat die Entartung
$g_0=4$, und das nächste Niveau, mit der Entartung $g_1=2$, liegt bei
$\varepsilon_1=hc\times\SI{\val{s254-cl-nu}}{\per\centi\metre}$, also
$\varepsilon_1/k_\mathrm{B}=\SI{\val{s254-cl-th}}{\kelvin}$, darüber;
```
Proposed:
```tex
Sein Grundniveau hat die Entartung
$g_0=4$. Das nächste Niveau mit der Entartung $g_1=2$ liegt um
$\varepsilon_1=hc\times\SI{\val{s254-cl-nu}}{\per\centi\metre}$ darüber, entsprechend
$\varepsilon_1/k_\mathrm{B}=\SI{\val{s254-cl-th}}{\kelvin}$;
```
Reason: "liegt bei …, also …, darüber" leaves "darüber" stranded after two appositions; German says "liegt um … darüber".

**F140** · Where: ch25_04.tex:402–403 · Severity: suggestion · Pattern: F
Now:
```tex
und $\langle\varepsilon\rangle_\mathrm{E}$ nähert sich $g_1\varepsilon_1/(g_0+g_1)$, der
Energie des oberen Niveaus mal seinem Anteil an den Zuständen.
```
Proposed:
```tex
und $\langle\varepsilon\rangle_\mathrm{E}$ strebt gegen $g_1\varepsilon_1/(g_0+g_1)$, die
Energie des oberen Niveaus mal seinem Anteil an den Zuständen.
```
Reason: "nähert sich … nähert sich" in one sentence.

**F141** · Where: ch25_04.tex:427–429 · Severity: suggestion · Pattern: B
Now:
```tex
Für Chloratome erreicht das Maximum $\val{s254-cl-Cpk}R$, also
\SI{\val{s254-cl-CpkJ}}{\joule\per\kelvin\per\mole}, nahe \SI{\val{s254-cl-Tpk}}{\kelvin}, bei
$x=\val{s254-cl-xpk}$.
```
Proposed:
```tex
Für Chloratome erreicht das Maximum nahe \SI{\val{s254-cl-Tpk}}{\kelvin}, bei
$x=\val{s254-cl-xpk}$, den Wert $\val{s254-cl-Cpk}R$, also
\SI{\val{s254-cl-CpkJ}}{\joule\per\kelvin\per\mole}.
```
Reason: three comma tails after the value; the known conditions belong in front.

**F142** · Where: ch25_04.tex:434–437 · Severity: should-fix · Pattern: B
Now:
```tex
Tabellen für Chloratome, aus denselben Niveaus berechnet, geben
$C_{p,\mathrm{m}}=\SI{\val{s254-cl-jcp}}{\joule\per\kelvin\per\mole}$ bei
\SI{\val{s254-cl-jT}}{\kelvin} an, \SI{\val{s254-cl-jex}}{\joule\per\kelvin\per\mole} über den
$\frac{5}{2}R$ der Translation allein.
```
Proposed:
```tex
Tabellen für Chloratome, aus denselben Niveaus berechnet, geben bei
\SI{\val{s254-cl-jT}}{\kelvin} den Wert
$C_{p,\mathrm{m}}=\SI{\val{s254-cl-jcp}}{\joule\per\kelvin\per\mole}$ an; das sind
\SI{\val{s254-cl-jex}}{\joule\per\kelvin\per\mole} mehr als die
$\frac{5}{2}R$ der Translation allein.
```
Reason: P4: a value after the verb particle "an", directly after another value.

**F143** · Where: ch25_04.tex:438–439 · Severity: suggestion · Pattern: C
Now:
```tex
sodass ein für Chloratome ohne ihre elektronischen Niveaus berechnetes
$C_{p,\mathrm{m}}$ um \val{s254-cl-pct298}\,\% zu niedrig wäre.
```
Proposed:
```tex
sodass $C_{p,\mathrm{m}}$ um \val{s254-cl-pct298}\,\% zu niedrig wäre,
wenn wir es für Chloratome ohne ihre elektronischen Niveaus berechneten.
```
Reason: an eight-word participle chain before the noun.

**F144** · Where: ch25_04.tex:439–441 · Severity: suggestion · Pattern: E
Now:
```tex
Maxima dieser Art treten auch in
Festkörpern auf, die Ionen mit dicht beieinanderliegenden tiefen Niveaus enthalten, oft bei wenigen
Kelvin, wo die Wärmekapazität des Gitters klein ist.
```
Proposed:
```tex
Maxima dieser Art treten auch in
Festkörpern auf, die Ionen mit dicht beieinanderliegenden tiefen Niveaus enthalten. Dort liegen sie oft bei wenigen
Kelvin, wo die Wärmekapazität des Gitters klein ist.
```
Reason: "oft bei wenigen Kelvin" after the relative clause seems to describe the levels.

**F145** · Where: ch25_04.tex:462–463 · Severity: suggestion · Pattern: B
Now:
```tex
Parawasserstoff muss $J=2$ erreichen,
$6k_\mathrm{B}\Theta_\mathrm{R}$ über seinem Grundniveau, bevor er Rotationsenergie aufnimmt, und
```
Proposed:
```tex
Parawasserstoff nimmt erst Rotationsenergie auf, wenn er das Niveau $J=2$ erreicht, das
$6k_\mathrm{B}\Theta_\mathrm{R}$ über seinem Grundniveau liegt, und
```
Reason: verbless apposition between the two clauses.

**F146** · Where: ch25_04.tex:466–468 · Severity: suggestion · Pattern: B
Now:
```tex
Orthowasserstoff beginnt in $J=1$ und muss $J=3$ erreichen,
weitere $10k_\mathrm{B}\Theta_\mathrm{R}$ höher, sodass sein Anteil noch länger klein bleibt, nur
$\val{s254-h2-o100}R$ bei \SI{\val{s254-h2-T100}}{\kelvin}.
```
Proposed:
```tex
Orthowasserstoff beginnt in $J=1$ und muss das Niveau $J=3$ erreichen,
das weitere $10k_\mathrm{B}\Theta_\mathrm{R}$ höher liegt. Sein Anteil bleibt daher noch länger klein und beträgt bei \SI{\val{s254-h2-T100}}{\kelvin} nur
$\val{s254-h2-o100}R$.
```
Reason: two verbless appositions in one sentence.

**F147** · Where: ch25_04.tex:486–489 · Severity: should-fix · Pattern: E
Now:
```tex
Eine Gleichgewichtsmischung der beiden Formen hat die Zustandssumme
$q_\mathrm{para}+q_\mathrm{ortho}$, mit dem Spingewicht 3 in $q_\mathrm{ortho}$
(Abschnitt~\ref{sec-ch25-transrot}) und jedem Niveau von $J=0$ aus gemessen, und ihre
Wärmekapazität ergibt eine dritte Kurve.
```
Proposed:
```tex
Eine Gleichgewichtsmischung der beiden Formen hat die Zustandssumme
$q_\mathrm{para}+q_\mathrm{ortho}$; dabei trägt $q_\mathrm{ortho}$ das Spingewicht 3
(Abschnitt~\ref{sec-ch25-transrot}), und jedes Niveau ist von $J=0$ aus gemessen. Die
Wärmekapazität der Mischung ergibt eine dritte Kurve.
```
Reason: "mit … und jedem Niveau … gemessen" is an English absolute construction; "ihre" then has three candidates.

**F148** · Where: ch25_04.tex:499–500 · Severity: should-fix · Pattern: C
Now:
```tex
behält daher das Hochtemperaturverhältnis von drei Orthomolekülen zu einem
Paramolekül, das die Spingewichte festlegen.
```
Proposed:
```tex
behält daher das von den Spingewichten festgelegte Hochtemperaturverhältnis von drei Orthomolekülen zu einem
Paramolekül.
```
Reason: "das" can point to "Paramolekül" or to "Hochtemperaturverhältnis".

### ch25_04_practice.tex

**F149** · Where: ch25_04_practice.tex:9–10 · Severity: suggestion · Pattern: E
Now:
```tex
Chloratome haben ein Grundniveau der Entartung 4 und, bei
$\varepsilon_1/k_\mathrm{B}=\SI{\val{s254-cl-th}}{\kelvin}$ darüber, ein Niveau der Entartung 2.
```
Proposed:
```tex
Chloratome haben ein Grundniveau der Entartung 4; um
$\varepsilon_1/k_\mathrm{B}=\SI{\val{s254-cl-th}}{\kelvin}$ darüber liegt ein Niveau der Entartung 2.
```
Reason: the inserted position splits the coordinated objects.

**F150** · Where: ch25_04_practice.tex:11–13 · Severity: suggestion · Pattern: B
Now:
```tex
und bei
\SI{\val{s254-p1-Tf}}{\kelvin}, einer in einer Methan-Luft-Flamme auf einem Laborbrenner gemessenen
Temperatur.
```
Proposed:
```tex
und bei
\SI{\val{s254-p1-Tf}}{\kelvin}; diese Temperatur wurde in einer Methan-Luft-Flamme auf einem Laborbrenner
gemessen.
```
Reason: trailing apposition with a participle chain before the noun.

**F151** · Where: ch25_04_practice.tex:16–18 · Severity: suggestion · Pattern: A
Now:
```tex
für Kohlenstoffdioxid an, und die Tabellen geben für Sauerstoff, das andere
zweiatomige Gas der Luft, im idealen Gaszustand den Wert
$C_{p,\mathrm{m}}=\SI{\val{s254-p2-o2-cp}}{\joule\per\kelvin\per\mole}$ an.
```
Proposed:
```tex
für Kohlenstoffdioxid an. Für Sauerstoff, das andere
zweiatomige Gas der Luft, nennen die Tabellen im idealen Gaszustand den Wert
$C_{p,\mathrm{m}}=\SI{\val{s254-p2-o2-cp}}{\joule\per\kelvin\per\mole}$.
```
Reason: "gibt … an, und … geben … an" repeats the verb in an ", und" chain.

**F152** · Where: ch25_04_practice.tex:41–43 · Severity: suggestion · Pattern: C
Now:
```tex
Ein paramagnetisches Salz, das in einem Kryostaten gekühlt wird,
enthält Ionen, deren zwei tiefste Niveaus, jedes zweifach entartet,
\SI{\val{s254-p6-nu}}{\per\centi\metre} auseinanderliegen
```
Proposed:
```tex
Ein paramagnetisches Salz wird in einem Kryostaten gekühlt.
Die zwei tiefsten Niveaus seiner Ionen sind jeweils zweifach entartet und liegen
\SI{\val{s254-p6-nu}}{\per\centi\metre} auseinander
```
Reason: three nested levels ("Salz, das …", "Ionen, deren …", "jedes …") before the verb.

### ch25_04_solutions.tex

**F153** · Where: ch25_04_solutions.tex:4–6 · Severity: suggestion · Pattern: B
Now:
```tex
seine elektronische Energie nähert sich also
einer Obergrenze, der Energie des oberen Niveaus mal seinem Anteil an den Zuständen; ist diese fast
erreicht,
```
Proposed:
```tex
seine elektronische Energie nähert sich also
einer Obergrenze, nämlich der Energie des oberen Niveaus mal seinem Anteil an den Zuständen. Ist diese Grenze fast
erreicht,
```
Reason: "diese" can point to the limit or to the energy.

**F154** · Where: ch25_04_solutions.tex:9–11 · Severity: should-fix · Pattern: B
Now:
```tex
Mit $g_0=4$ und $g_1=2$ wird die mittlere Energie aus dem Text,
$\langle\varepsilon\rangle_\mathrm{E}=g_1\varepsilon_1/(g_0\mathrm{e}^x+g_1)$ mit
$x=\varepsilon_1/(k_\mathrm{B}T)$, zu $\varepsilon_1/(2\mathrm{e}^x+1)$.
```
Proposed:
```tex
Die mittlere Energie aus dem Text ist
$\langle\varepsilon\rangle_\mathrm{E}=g_1\varepsilon_1/(g_0\mathrm{e}^x+g_1)$ mit
$x=\varepsilon_1/(k_\mathrm{B}T)$; mit $g_0=4$ und $g_1=2$ wird sie zu $\varepsilon_1/(2\mathrm{e}^x+1)$.
```
Reason: a formula with its own "mit"-clause between "wird" and "zu".

**F155** · Where: ch25_04_solutions.tex:102–103 · Severity: suggestion · Pattern: C
Now:
```tex
sodass sein $\Theta_\mathrm{V}$ um den Faktor \val{s254-c1-ratio} niedriger ist als das von
Stickstoff; schon bei \SI{\val{s254-c1-T90}}{\kelvin} enthält seine Schwingung
```
Proposed:
```tex
sodass das $\Theta_\mathrm{V}$ von Iod um den Faktor \val{s254-c1-ratio} niedriger ist als das von
Stickstoff; schon bei \SI{\val{s254-c1-T90}}{\kelvin} enthält die Schwingung von Iod
```
Reason: "sein" has no singular antecedent ("Iodatome", "Bindung").

**F156** · Where: ch25_04_solutions.tex:132–133 · Severity: suggestion · Pattern: F
Now:
```tex
der Übergang setzt also nur etwa den Anteil \val{s254-c2-ratio} der
Energie frei, die am Siedepunkt frei wird.
```
Proposed:
```tex
der Übergang setzt also nur etwa den Anteil \val{s254-c2-ratio} der
Energie frei, die am Siedepunkt abgegeben wird.
```
Reason: "setzt … frei, die … frei wird".

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 4 | 9 | 13 |
| B trailing appositions, formulas or values misplaced (§3c) | 15 | 49 | 64 |
| C nested relatives, participle chains, ambiguous pronouns | 22 | 12 | 34 |
| D calques | 1 | 19 | 20 |
| E English information order | 2 | 11 | 13 |
| F same stem twice | 0 | 9 | 9 |
| G nominal style | 1 | 2 | 3 |
| **Total** | **45** | **111** | **156** |

Paragraphs: 236 units (prose blocks of the four sections, each with its captions, boxes and displays; the opener;
each practice item, challenge and solution counted once; counted by script). 38 contain at least one should-fix:
**16.1 %**. With suggestions, 107 units (45.3 %) carry a flag.

Every **Now** was verified by script as an exact, unique substring of its file (text mode), with no two flags
overlapping; every `\val`, `\SI`, `\ref`, `\label`, `\term` and `\engl` token and every digit of **Now** is kept in
**Proposed**.

Not flagged on purpose: short "das das" or "die die" relatives that read normally ("einen für jedes Molekül, das das
Quant tragen könnte"), relative clauses whose plural or singular verb settles subject and object, the book's
"wir"/"Sie" register, titles, locked terms, and the many sentences that are merely phrased differently from how I
would phrase them. Outside this role: the alt texts of the two photos begin with "Foto", while the term base header
prescribes "Photo-" (for the language checker).

## Verdict

Chapter 25 is correct, terminologically clean German, and its derivations, worked examples and most solutions read
naturally. To a German professor of physical chemistry it still reads like a careful translation in about one
paragraph in six: values, formulas and appositions trail after the verb as in English (more than a third of all
flags), and the should-fix cases are led by relative pronouns and "ihr/sie" that can point to two nouns, several
"die die" among them. The stiffness clusters in 25.1 (the counting argument and the origin of 1/T), the
number-carrying prose of 25.2 and 25.3, and the hydrogen paragraphs of 25.4.

## For OS

- F69 (ch25_02.tex:226): "Elektronenvolt über dem Grundzustand" renders "electronvolts above"; the proposal adds
  "einige", which the English implies by the plural but does not state.

Every other proposed rewrite was checked against `book/src/ch25_*.tex`; each keeps all statements, conditions, signs
and numbers. Three rewrites add a connective that the English carries by word order: "also" (F130), "daher" (F146)
and "Dadurch" (F132).
