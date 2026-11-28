# Fluency flags, Chapter 26 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md`, `translations/de/checks/ch10/fluency_sample_os.md`, CLAUDE.md rules 1–3;
  format model `translations/de/checks/ch10/fluency_flags.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch26_opener.tex`,
  `ch26_01.tex` … `ch26_03.tex`, `ch26_01_practice.tex` … `ch26_03_practice.tex`, `ch26_01_solutions.tex` …
  `ch26_03_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\term` and math is kept; no number is typed (the numbers that stand in the German as digits, such as 1932, 1
  and 4, are carried over unchanged).
- Pronoun rule (role 0.2): no proposal leaves a relative pronoun that can point to two nouns or be read as subject
  and object. Many flags exist mainly to remove such a pronoun from the current text (F7, F8, F13, F19, F20, F25,
  F26, F31, F38, F49, F53, F68, F69, F70, F71, F82, F83, F86, F92, F93, F96, F97, F110, F112).
- Working copy as of the check: `ch26_01.tex` carried an uncommitted edit at line 51 ("statistische Thermodynamik"
  for "statistische Mechanik", made outside this run); F7 quotes the edited line.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains and ambiguous relative pronouns; (D) calques;
  (E) English information order, including pronouns whose referent is unclear; (F) the same stem twice;
  (G) nominal style.

## Flags

### ch26_opener.tex

**F1** · Where: ch26_opener.tex:4–7 · Severity: should-fix · Pattern: A
Now:
```tex
{Die Entropie eines Gases lässt sich ohne Kalorimeter berechnen, aus der Masse, der Bindungslänge
und der Schwingungsfrequenz eines Moleküls, und die Gleichgewichtskonstante einer Gasreaktion aus
denselben Daten und der Energieänderung zwischen den tiefsten Niveaus der Produkte und der
Reaktanten.
```
Proposed:
```tex
{Die Entropie eines Gases lässt sich ohne Kalorimeter aus der Masse, der Bindungslänge
und der Schwingungsfrequenz eines Moleküls berechnen. Die Gleichgewichtskonstante einer Gasreaktion
ergibt sich aus denselben Daten und der Energieänderung zwischen den tiefsten Niveaus der Produkte
und der Reaktanten.
```
Reason: the sources trail after "berechnen", and the second clause borrows that verb across ", und".

### ch26_01.tex

**F2** · Where: ch26_01.tex:8–10 · Severity: suggestion · Pattern: B
Now:
```tex
Jeder Stoß ändert sie, und über viele Stöße streut sie um ihren Mittelwert
$\tfrac{3}{2}k_\mathrm{B}T$ (Gl.~\ref{eq-ch01-spd-ke}), mit einer quadratisch gemittelten
Schwankung von \val{s261-one-pct}\,\% dieses Mittelwerts.
```
Proposed:
```tex
Jeder Stoß ändert sie, und über viele Stöße streut sie um ihren Mittelwert
$\tfrac{3}{2}k_\mathrm{B}T$ (Gl.~\ref{eq-ch01-spd-ke}); die quadratisch gemittelte
Schwankung beträgt \val{s261-one-pct}\,\% dieses Mittelwerts.
```
Reason: the new fact hangs as a "mit" tail after the reference.

**F3** · Where: ch26_01.tex:13–14 · Severity: should-fix · Pattern: D
Now:
```tex
ein reales Gas ist dagegen eine
Menge von Molekülen
```
Proposed:
```tex
ein wirkliches Gas ist dagegen eine
Menge von Molekülen
```
Reason: "reales Gas" is the book's term for a non-ideal gas (term base, Chapter 1); the English "a real gas" here means an actual gas.

**F4** · Where: ch26_01.tex:24–26 · Severity: suggestion · Pattern: B
Now:
```tex
Für Moleküle, die nicht wechselwirken, wird die
Zustandssumme der Probe aus der molekularen aufgebaut, mit einem Faktor $1/N!$, wenn die Moleküle
identisch sind.
```
Proposed:
```tex
Für Moleküle, die nicht wechselwirken, wird die
Zustandssumme der Probe aus der molekularen aufgebaut; sind die Moleküle identisch, kommt ein
Faktor $1/N!$ hinzu.
```
Reason: the condition and the factor trail after the verb as an English "with … when" tail.

**F5** · Where: ch26_01.tex:35–36 · Severity: suggestion · Pattern: B
Now:
```tex
so hätte die Probe bereits $2^N$ davon,
die Zahl aus Abschnitt~\ref{sec-ch04-spontaneous}.
```
Proposed:
```tex
so hätte die Probe bereits $2^N$ davon;
diese Zahl kennen wir aus Abschnitt~\ref{sec-ch04-spontaneous}.
```
Reason: trailing apposition after the clause; ", die Zahl" first reads as a relative clause.

**F6** · Where: ch26_01.tex:42–43 · Severity: suggestion · Pattern: B
Now:
```tex
$\mathcal{N}$ von Kopien der Probe, jede mit denselben Werten von $N$, $V$ und $T$ und jede frei,
sich in einem beliebigen ihrer Zustände zu befinden.
```
Proposed:
```tex
$\mathcal{N}$ von Kopien der Probe. Alle Kopien haben dieselben Werte von $N$, $V$ und $T$, und jede
kann sich in einem beliebigen ihrer Zustände befinden.
```
Reason: two verbless English absolute phrases ("jede mit …, jede frei, …") trail the definition.

**F7** · Where: ch26_01.tex:51–53 · Severity: should-fix · Pattern: C
Now:
```tex
Die statistische Thermodynamik nimmt an, dass es über eine hinreichend
lange Zeit in jedem Zustand einen Anteil der Zeit verbringt, der gleich dem Anteil der Kopien ist,
die sich zu einem beliebigen Zeitpunkt in diesem Zustand befinden.
```
Proposed:
```tex
Die statistische Thermodynamik nimmt an, dass für jeden Zustand der Anteil der Zeit,
den das System über einen hinreichend langen Zeitraum dort verbringt, gleich dem Anteil der Kopien ist,
die sich zu einem beliebigen Zeitpunkt in diesem Zustand befinden.
```
Reason: "es" points back two sentences to "System", "Zeit … Zeit" repeats, and "der … die" stacks two relatives; the rewrite puts the known (time share) first and leaves only unambiguous pronouns ("den" accusative, "die sich" plural).

**F8** · Where: ch26_01.tex:55–56 · Severity: suggestion · Pattern: C
Now:
```tex
erlaubt es, einen Mittelwert über die Zeit, der schwer zu berechnen ist, durch einen Mittelwert über
die Kopien zu ersetzen, der eine Abzählung ist.
```
Proposed:
```tex
erlaubt es, einen schwer zu berechnenden Mittelwert über die Zeit durch einen Mittelwert über
die Kopien zu ersetzen, also durch eine Abzählung.
```
Reason: a relative clause splits the infinitive, and the second "der" can point to either "Mittelwert".

**F9** · Where: ch26_01.tex:81–82 · Severity: suggestion · Pattern: C
Now:
```tex
und sie spielt die Rolle, die die molekulare Zustandssumme $q$ in
Abschnitt~\ref{sec-ch25-partition} gespielt hat.
```
Proposed:
```tex
und sie spielt dieselbe Rolle wie die molekulare Zustandssumme $q$ in
Abschnitt~\ref{sec-ch25-partition}.
```
Reason: "die die" (OS's P3 pattern) where a comparison does the job.

**F10** · Where: ch26_01.tex:83 · Severity: suggestion · Pattern: D
Now:
```tex
So gelesen wie $q$, zählt $Q$
```
Proposed:
```tex
Wie $q$ zählt auch $Q$
```
Reason: the participle opener renders "Read as q was"; German says it with "wie … auch".

**F11** · Where: ch26_01.tex:100 · Severity: suggestion · Pattern: D
Now:
```tex
Dieselbe Regel wirkt nun auf die ganze Probe.
```
Proposed:
```tex
Dieselbe Regel gilt nun für die ganze Probe.
```
Reason: "wirkt auf" renders "acts on"; a rule "gilt für".

**F12** · Where: ch26_01.tex:114 · Severity: suggestion · Pattern: B
Now:
```tex
so schrumpft $Q$ auf deren Anzahl, 1 bei einem einzigen tiefsten Zustand, und $U$ nähert
```
Proposed:
```tex
so schrumpft $Q$ auf deren Anzahl (1 bei einem einzigen tiefsten Zustand), und $U$ nähert
```
Reason: the bare value between commas reads as a list item; parentheses mark it as the special case.

**F13** · Where: ch26_01.tex:122–123 · Severity: should-fix · Pattern: B
Now:
```tex
Varianz, den Mittelwert von $(E-U)^2$ über die Kopien, und durch deren Quadratwurzel, die
quadratisch gemittelte Schwankung $\Delta E_\mathrm{rms}$.
```
Proposed:
```tex
Varianz, also den Mittelwert von $(E-U)^2$ über die Kopien, und durch die Quadratwurzel der Varianz, die
quadratisch gemittelte Schwankung $\Delta E_\mathrm{rms}$.
```
Reason: "deren" can point to the copies or to the variance; two appositions in one clause.

**F14** · Where: ch26_01.tex:144–145 · Severity: suggestion · Pattern: E
Now:
```tex
Die Produktregel aus Abschnitt~\ref{sec-ch00-calculus} leitet ein Produkt ab als Ableitung des
ersten Faktors mal den zweiten plus den ersten Faktor mal die Ableitung des zweiten.
```
Proposed:
```tex
Nach der Produktregel aus Abschnitt~\ref{sec-ch00-calculus} ist die Ableitung eines Produkts die Ableitung des
ersten Faktors mal den zweiten plus den ersten Faktor mal die Ableitung des zweiten.
```
Reason: "leitet … ab als" closes the verb and then reopens it with an English "as".

**F15** · Where: ch26_01.tex:151–152 · Severity: suggestion · Pattern: A
Now:
```tex
$\mathrm{d}\beta/\mathrm{d}T=-1/(k_\mathrm{B}T^2)$, ihr Kehrwert ist also
$\mathrm{d}T/\mathrm{d}\beta=-k_\mathrm{B}T^2$, und
```
Proposed:
```tex
$\mathrm{d}\beta/\mathrm{d}T=-1/(k_\mathrm{B}T^2)$. Ihr Kehrwert ist also
$\mathrm{d}T/\mathrm{d}\beta=-k_\mathrm{B}T^2$, und damit gilt
```
Reason: comma splice of three statements; the last one ends in a bare formula without a verb.

**F16** · Where: ch26_01.tex:157 · Severity: should-fix · Pattern: B
Now:
```tex
Die Streuung der Energie ist also an eine gemessene Eigenschaft geknüpft, die Wärmekapazität.
```
Proposed:
```tex
Die Streuung der Energie ist also an eine gemessene Eigenschaft geknüpft: an die Wärmekapazität.
```
Reason: ", die Wärmekapazität" after the verb first reads as the start of a relative clause (§3c).

**F17** · Where: ch26_01.tex:170–171 · Severity: should-fix · Pattern: B
Now:
```tex
wächst proportional zu $E^{3N/2}$, ein Faktor
$E^{1/2}$ für jede der $3N$ Komponenten der Impulse der Atome.
```
Proposed:
```tex
wächst proportional zu $E^{3N/2}$: Jede der
$3N$ Komponenten der Impulse der Atome trägt einen Faktor $E^{1/2}$ bei.
```
Reason: the nominative "ein Faktor …" hangs without a verb after the clause.

**F18** · Where: ch26_01.tex:172–173 · Severity: suggestion · Pattern: B
Now:
```tex
ist die Steigung dieser Zahl mal $\mathrm{d}E$, proportional zu
$E^{3N/2-1}\,\mathrm{d}E$, und jeder dieser Zustände
```
Proposed:
```tex
ist die Steigung dieser Zahl mal $\mathrm{d}E$ und damit proportional zu
$E^{3N/2-1}\,\mathrm{d}E$; jeder dieser Zustände
```
Reason: the proportionality trails as an apposition between two main clauses.

**F19** · Where: ch26_01.tex:179–180 · Severity: should-fix · Pattern: E
Now:
```tex
hier bestimmt sie
ihre Energie.
```
Proposed:
```tex
hier bestimmt sie
die Energie der Moleküle.
```
Reason: "sie … ihre" can both point to the narrowing ("Verschmälerung"); the English "their" means the molecules.

**F20** · Where: ch26_01.tex:201–202 · Severity: should-fix · Pattern: C
Now:
```tex
$U$, und eine einzelne solche Probe, über die Zeit beobachtet, zeigt sie als eine Energie, die um
ihren Mittelwert wandert.
```
Proposed:
```tex
$U$. Beobachten wir eine einzelne solche Probe über die Zeit, so erscheint die Schwankung als eine
Energie, die um ihren Mittelwert wandert.
```
Reason: a participle insertion splits subject and verb, and "sie" (sample or spread, both feminine) is unclear.

**F21** · Where: ch26_01.tex:210–211 · Severity: suggestion · Pattern: A
Now:
```tex
\step{Vorgehen} Gleichung~\ref{eq-ch26-can-fluct} mit der Wärmekapazität eines Mols verwenden, und
$U=\tfrac{3}{2}nRT$ für ein einatomiges Gas.
```
Proposed:
```tex
\step{Vorgehen} Gleichung~\ref{eq-ch26-can-fluct} mit der Wärmekapazität eines Mols verwenden;
für ein einatomiges Gas gilt $U=\tfrac{3}{2}nRT$.
```
Reason: after ", und" the formula has no verb.

**F22** · Where: ch26_01.tex:231 · Severity: suggestion · Pattern: B
Now:
```tex
Absolut gesehen ist die Schwankung nicht klein, etwa das
```
Proposed:
```tex
Absolut gesehen ist die Schwankung nicht klein: Sie beträgt etwa das
```
Reason: the value trails as an apposition to the adjective "klein".

**F23** · Where: ch26_01.tex:239–241 · Severity: should-fix · Pattern: B
Now:
```tex
Berechnen Sie $C_V$ aus der molaren Wärmekapazität von massivem Kupfer bei konstantem Druck,
$C_{p,\mathrm{m}}=\val{s261-yt-cp}\ \mathrm{J\,K^{-1}\,mol^{-1}}$, die Sie anstelle von
$C_{V,\mathrm{m}}$ verwenden.
```
Proposed:
```tex
Berechnen Sie $C_V$ aus der molaren Wärmekapazität
$C_{p,\mathrm{m}}=\val{s261-yt-cp}\ \mathrm{J\,K^{-1}\,mol^{-1}}$ von massivem Kupfer bei konstantem
Druck, und verwenden Sie diesen Wert anstelle von $C_{V,\mathrm{m}}$.
```
Reason: the value stands after the wrong noun ("Druck"), and the relative "die" reaches back over it (§3c).

**F24** · Where: ch26_01.tex:277–278 · Severity: suggestion · Pattern: D
Now:
```tex
und die Steigung dieses Ausdrucks gegen die Temperatur ist Einsteins Wärmekapazität,
Gl.~\ref{eq-ch13-dis-einstein}.
```
Proposed:
```tex
und die Ableitung dieses Ausdrucks nach der Temperatur ist Einsteins Wärmekapazität
(Gl.~\ref{eq-ch13-dis-einstein}).
```
Reason: "Steigung … gegen die Temperatur" renders "slope against temperature"; the trailing equation reference reads as an apposition.

**F25** · Where: ch26_01.tex:294 · Severity: suggestion · Pattern: E
Now:
```tex
\ref{prc-ch26-can-crowding} zeigt, wo sie versagt)
```
Proposed:
```tex
\ref{prc-ch26-can-crowding} zeigt, wo die Bedingung verletzt ist)
```
Reason: the nearest feminine noun is "Zahl der Moleküle"; the English "it" is the condition.

**F26** · Where: ch26_01.tex:354–356 · Severity: should-fix · Pattern: C
Now:
```tex
Die Entropie, die freie Energie und die freie Enthalpie, die aus $\ln Q$ selbst
aufgebaut werden und nicht aus seinen Ableitungen bei festem $N$, hingen sonst davon ab, ob wir uns
die Wand dazudenken.
```
Proposed:
```tex
Die Entropie, die freie Energie und die freie Enthalpie werden aus $\ln Q$ selbst
aufgebaut und nicht aus seinen Ableitungen bei festem $N$; sie hingen sonst davon ab, ob wir uns
die Wand dazudenken.
```
Reason: the relative "die" can belong to "freie Enthalpie" alone, and 22 words separate subject and verb.

**F27** · Where: ch26_01.tex:357–359 · Severity: should-fix · Pattern: B
Now:
```tex
ohne das $N!$ würde das Vereinigen zweier Proben aus je einem Mol
desselben Gases sie um die Mischungsentropie von Gl.~\ref{eq-ch07-idl-smix} erhöhen, also um
\SI{\val{s261-mc-smix}}{\joule\per\kelvin}, ein Zuwachs, den keine Messung findet.
```
Proposed:
```tex
ohne das $N!$ würde sie beim Vereinigen zweier Proben aus je einem Mol
desselben Gases um die Mischungsentropie von Gl.~\ref{eq-ch07-idl-smix} steigen, also um
\SI{\val{s261-mc-smix}}{\joule\per\kelvin}. Diesen Zuwachs findet keine Messung.
```
Reason: the object "sie" sits deep in the clause after a long subject, and the clause ends in a trailing apposition.

**F28** · Where: ch26_01.tex:368–370 · Severity: should-fix · Pattern: G
Now:
```tex
wird der
Faktor $V^N$ dann durch das Integral des Boltzmann-Faktors der gesamten potentiellen Energie über die
Orte aller Moleküle ersetzt. Ohne Wechselwirkungen ist dieser Faktor überall 1
```
Proposed:
```tex
wird der
Faktor $V^N$ dann durch ein Integral über die Orte aller Moleküle ersetzt; integriert wird der
Boltzmann-Faktor der gesamten potentiellen Energie. Ohne Wechselwirkungen ist dieser Boltzmann-Faktor überall 1
```
Reason: three stacked genitives with "über die Orte" attached last, and "dieser Faktor" can mean $V^N$.

**F29** · Where: ch26_01.tex:375–377 · Severity: should-fix · Pattern: B
Now:
```tex
Er hängt nur vom Paarpotential $E_\mathrm{p}(r)$ ab, der potentiellen
Energie zweier Moleküle, deren Mittelpunkte den Abstand $r$ haben, gemessen von der des getrennten
Paares (null bei unendlichem Abstand, Abbildung~\ref{fig-ch01-rea-potential}); es gilt
```
Proposed:
```tex
Er hängt nur vom Paarpotential $E_\mathrm{p}(r)$ ab. Das ist die potentielle
Energie zweier Moleküle, deren Mittelpunkte den Abstand $r$ haben, bezogen auf die des getrennten
Paares (null bei unendlichem Abstand, Abbildung~\ref{fig-ch01-rea-potential}). Es gilt
```
Reason: a 30-word definition trails after "ab" as a dative apposition with a participle tail.

**F30** · Where: ch26_01.tex:387–388 · Severity: suggestion · Pattern: E
Now:
```tex
und $B$ sinkt. Es sinkt stärker bei tiefer
Temperatur, wo der Faktor am größten ist.
```
Proposed:
```tex
und $B$ sinkt. Bei tiefer
Temperatur, wo der Faktor am größten ist, sinkt $B$ stärker.
```
Reason: "Es" for the virial coefficient; German puts the condition first and the new point last.

**F31** · Where: ch26_01.tex:388–390 · Severity: should-fix · Pattern: C
Now:
```tex
Die beiden Beiträge heben sich bei der Boyle-Temperatur
aus Abbildung~\ref{fig-ch01-rea-boyle} auf, die wir nun auf die Form des Potentials zurückführen
können.
```
Proposed:
```tex
Bei der Boyle-Temperatur
aus Abbildung~\ref{fig-ch01-rea-boyle} heben sich die beiden Beiträge auf; diese Temperatur können wir
nun auf die Form des Potentials zurückführen.
```
Reason: after "auf" the relative "die" can point to "Abbildung" as well as to "Boyle-Temperatur".

**F32** · Where: ch26_01.tex:390 · Severity: suggestion · Pattern: E
Now:
```tex
Eine Messung von $B$, durch Kompression eines Gases, gibt
```
Proposed:
```tex
Eine Messung von $B$ durch Kompression eines Gases gibt
```
Reason: the commas copy the English insertion; in German the phrase belongs to "Messung".

**F33** · Where: ch26_01.tex:393–395 · Severity: should-fix · Pattern: B
Now:
```tex
Ein gängiges Modell für diese Form ist das Lennard-Jones-Potential, eine steile Abstoßung, die mit
$r^{-12}$ abfällt, und eine Anziehung, die mit $r^{-6}$ abfällt, mit einer Potentialtiefe und einem
Größenparameter als seinen zwei Parametern (\ref{chl-ch00-clc-lj}).
```
Proposed:
```tex
Ein gängiges Modell für diese Form ist das Lennard-Jones-Potential: eine steile Abstoßung, die mit
$r^{-12}$ abfällt, und eine Anziehung, die mit $r^{-6}$ abfällt. Seine zwei Parameter sind eine
Potentialtiefe und ein Größenparameter (\ref{chl-ch00-clc-lj}).
```
Reason: a double apposition and an English "with … as its two parameters" tail.

**F34** · Where: ch26_01.tex:396–397 · Severity: suggestion · Pattern: C
Now:
```tex
an die \val{s261-bt-n} Werte von $B$ für Argon an, die
Abbildung~\ref{fig-ch01-rea-boyle} zugrunde liegen, so erhält man
```
Proposed:
```tex
an die \val{s261-bt-n} Werte von $B$ für Argon aus
Abbildung~\ref{fig-ch01-rea-boyle} an, so erhält man
```
Reason: the relative clause reaches back over the closed verb "an" to "Werte".

**F35** · Where: ch26_01.tex:400–402 · Severity: suggestion · Pattern: E
Now:
```tex
Gl.~\ref{eq-ch26-can-virial} allen \val{s261-bt-n} Werten bis auf höchstens
\SI{\val{s261-lj-max}}{\centi\metre\cubed\per\mole}, von \SI{\val{s261-bt-Tmin}}{\kelvin} bis
\SI{\val{s261-bt-Tmax}}{\kelvin}, und geht
```
Proposed:
```tex
Gl.~\ref{eq-ch26-can-virial} von \SI{\val{s261-bt-Tmin}}{\kelvin} bis \SI{\val{s261-bt-Tmax}}{\kelvin}
allen \val{s261-bt-n} Werten mit Abweichungen von höchstens
\SI{\val{s261-lj-max}}{\centi\metre\cubed\per\mole} und geht
```
Reason: "bis auf … , von … bis …" stacks two "bis" phrases, and the range trails after the tolerance.

**F36** · Where: ch26_01.tex:421–422 · Severity: suggestion · Pattern: B
Now:
```tex
dessen Größenparameter, \SI{\val{s261-lj-sig}}{\pico\metre},
  und Potentialtiefe, $k_\mathrm{B}\times\SI{\val{s261-lj-ek}}{\kelvin}$, an diese Werte angepasst
```
Proposed:
```tex
dessen Größenparameter (\SI{\val{s261-lj-sig}}{\pico\metre})
  und Potentialtiefe ($k_\mathrm{B}\times\SI{\val{s261-lj-ek}}{\kelvin}$) an diese Werte angepasst
```
Reason: comma appositions inside a relative clause; parentheses keep the values at their nouns (§3c).

### ch26_01_practice.tex

**F37** · Where: ch26_01_practice.tex:19–20 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Schreiben Sie, mit der unteren Orientierung als Energienullpunkt, $q$ für eine Störstelle
und $Q$ für $N$ Störstellen auf.
```
Proposed:
```tex
(a) Wählen Sie die untere Orientierung als Energienullpunkt, und schreiben Sie $q$ für eine Störstelle
und $Q$ für $N$ Störstellen auf.
```
Reason: the English participle phrase is inserted inside the verb bracket "Schreiben … auf".

**F38** · Where: ch26_01_practice.tex:44–45 · Severity: should-fix · Pattern: C
Now:
```tex
die Temperaturänderung der Hülle, die eine Energieänderung dieser Größe bewirken
würde, $\Delta E_\mathrm{rms}/C_V$.
```
Proposed:
```tex
die durch eine Energieänderung dieser Größe bewirkte Temperaturänderung der Hülle,
$\Delta E_\mathrm{rms}/C_V$.
```
Reason: "die" can point to the shell or the temperature change and can be read as subject or object; the English says the energy change causes the temperature change.

**F39** · Where: ch26_01_practice.tex:56–59 · Severity: should-fix · Pattern: E
Now:
```tex
gilt,
wobei $T^*=k_\mathrm{B}T/\varepsilon$ ist und
$B^*=-2\pi\int_0^\infty(\mathrm{e}^{-u}-1)\,x^2\,\mathrm{d}x$, mit
$u=(4/T^*)(x^{-12}-x^{-6})$, nur über $T^*$ von der Temperatur abhängt.
```
Proposed:
```tex
gilt.
Dabei ist $T^*=k_\mathrm{B}T/\varepsilon$, und
$B^*=-2\pi\int_0^\infty(\mathrm{e}^{-u}-1)\,x^2\,\mathrm{d}x$ mit
$u=(4/T^*)(x^{-12}-x^{-6})$ hängt nur über $T^*$ von der Temperatur ab.
```
Reason: after "ist und" two formulas and a comma phrase come before the verb "abhängt"; the reader loses the subject.

**F40** · Where: ch26_01_practice.tex:59–62 · Severity: suggestion · Pattern: E
Now:
```tex
(b) Berechnen Sie mit dem
an die Viskosität des Argons angepassten Parametersatz aus \ref{chl-ch00-clc-lj},
$\sigma=\SI{\val{s261-v-sig}}{\pico\metre}$ und $\varepsilon/k_\mathrm{B}=\SI{\val{s261-v-ek}}{\kelvin}$,
den Wert von $B$
```
Proposed:
```tex
(b) Verwenden Sie den
an die Viskosität des Argons angepassten Parametersatz aus \ref{chl-ch00-clc-lj},
$\sigma=\SI{\val{s261-v-sig}}{\pico\metre}$ und $\varepsilon/k_\mathrm{B}=\SI{\val{s261-v-ek}}{\kelvin}$.
Berechnen Sie damit den Wert von $B$
```
Reason: a participle chain and two values stand between "Berechnen Sie" and its object.

**F41** · Where: ch26_01_practice.tex:74–76 · Severity: suggestion · Pattern: B
Now:
```tex
hat, jedes $q$ nun für das Volumen $2V$. Zeigen
Sie, dass $\ln Q$ der vereinigten Probe die Summe der Werte von $\ln Q$ der beiden Kolben ohne jede
Näherung um $2N\ln2$ übersteigt.
```
Proposed:
```tex
hat; jedes $q$ gilt nun für das Volumen $2V$. Zeigen
Sie ohne jede Näherung, dass $\ln Q$ der vereinigten Probe die Summe der Werte von $\ln Q$ der beiden
Kolben um $2N\ln2$ übersteigt.
```
Reason: a verbless absolute phrase, and "ohne jede Näherung" first attaches to "Kolben".

### ch26_02.tex

**F42** · Where: ch26_02.tex:13–15 · Severity: suggestion · Pattern: B
Now:
```tex
Hier folgt dieselbe Entropie aus der Zustandssumme von
Kapitel~25, für Atome über die Sackur-Tetrode-Gleichung und für Moleküle mit einem kleineren
Anteil, den Rotation und Schwingung hinzufügen.
```
Proposed:
```tex
Hier folgt dieselbe Entropie aus der Zustandssumme von
Kapitel~25: für Atome über die Sackur-Tetrode-Gleichung, für Moleküle zusätzlich mit einem kleineren
Anteil aus Rotation und Schwingung.
```
Reason: the two routes trail after the reference as English "for … and for …" tails.

**F43** · Where: ch26_02.tex:15–16 · Severity: should-fix · Pattern: D
Now:
```tex
Die beiden Wege stimmen für die meisten Stoffe
überein, und interessant sind die Fälle, in denen sie es nicht tun.
```
Proposed:
```tex
Für die meisten Stoffe stimmen die beiden Wege
überein; interessant sind die Fälle, in denen sie voneinander abweichen.
```
Reason: "in denen sie es nicht tun" renders "where they do not"; German repeats the verb or names the contrast.

**F44** · Where: ch26_02.tex:37 · Severity: suggestion · Pattern: D
Now:
```tex
wie es Abschnitt~\ref{sec-ch25-partition} tut,
```
Proposed:
```tex
wie in Abschnitt~\ref{sec-ch25-partition},
```
Reason: "wie es … tut" renders "as Section … does".

**F45** · Where: ch26_02.tex:41–44 · Severity: should-fix · Pattern: E
Now:
```tex
Erstens ergibt die Stirling-Formel $\ln N!\approx N\ln N-N$
(Abschnitt~\ref{sec-ch07-ideal}), auf jede Fakultät angewandt,
$\ln W=N\ln N-N-\sum_i(N_i\ln N_i-N_i)$, worin sich die beiden Terme $-N$ wegkürzen, weil
$\sum_i N_i=N$ ist.
```
Proposed:
```tex
Erstens wenden wir die Stirling-Formel $\ln N!\approx N\ln N-N$
(Abschnitt~\ref{sec-ch07-ideal}) auf jede Fakultät an und erhalten
$\ln W=N\ln N-N-\sum_i(N_i\ln N_i-N_i)$; darin kürzen sich die beiden Terme $-N$ weg, weil
$\sum_i N_i=N$ ist.
```
Reason: subject formula and object formula are separated only by a participle phrase; the object reads as a second apposition.

**F46** · Where: ch26_02.tex:50 · Severity: should-fix · Pattern: B
Now:
```tex
Zweitens legt die Boltzmann-Verteilung die Anteile fest, $N_i/N=\mathrm{e}^{-\beta\varepsilon_i}/q$
```
Proposed:
```tex
Zweitens legt die Boltzmann-Verteilung die Anteile $N_i/N=\mathrm{e}^{-\beta\varepsilon_i}/q$ fest
```
Reason: the formula identifies "Anteile" and stands after the verb (§3c).

**F47** · Where: ch26_02.tex:62 · Severity: should-fix · Pattern: B
Now:
```tex
eine große Zahl von Kopien der Probe durchführen, das kanonische Ensemble aus
```
Proposed:
```tex
eine große Zahl von Kopien der Probe durchführen, also für das kanonische Ensemble aus
```
Reason: the apposition after the verb reads as a new subject ("das kanonische Ensemble …").

**F48** · Where: ch26_02.tex:65–66 · Severity: should-fix · Pattern: E
Now:
```tex
Dieselben drei Schritte ergeben dann, pro Kopie, das Ergebnis mit $Q$
anstelle von $q^N$, für jede Probe bei fester Temperatur, ob mit oder ohne Wechselwirkungen,
```
Proposed:
```tex
Dieselben drei Schritte ergeben dann pro Kopie das Ergebnis mit $Q$
anstelle von $q^N$. Es gilt für jede Probe bei fester Temperatur, ob mit oder ohne Wechselwirkungen:
```
Reason: five comma-separated phrases before the displayed equation; the scope statement needs its own verb.

**F49** · Where: ch26_02.tex:71–73 · Severity: suggestion · Pattern: C
Now:
```tex
Das ist die Formel, die Abschnitt~\ref{sec-ch04-spontaneous} versprochen und
Abschnitt~\ref{sec-ch25-boltzmann} zu entwickeln begonnen hat, nun in einer Form, die nur die
Energieniveaus braucht.
```
Proposed:
```tex
Abschnitt~\ref{sec-ch04-spontaneous} hat diese Formel versprochen, und
Abschnitt~\ref{sec-ch25-boltzmann} hat begonnen, sie zu entwickeln; nun liegt sie in einer Form vor, die nur die
Energieniveaus braucht.
```
Reason: before an article-less "Abschnitt" the relative "die" can be read as subject; one verb "hat" serves two clauses.

**F50** · Where: ch26_02.tex:86–87 · Severity: should-fix · Pattern: E
Now:
```tex
Eine auf diese Weise berechnete Entropie, aus molekularen Energieniveaus über eine Zustandssumme,
heißt
```
Proposed:
```tex
Eine Entropie, die auf diese Weise aus molekularen Energieniveaus über eine Zustandssumme berechnet
wird, heißt
```
Reason: the source phrase is cut off from its participle and stands between commas without a verb.

**F51** · Where: ch26_02.tex:108 · Severity: suggestion · Pattern: E
Now:
```tex
dem $k_\mathrm{B}$-Fachen ihres Logarithmus
```
Proposed:
```tex
dem $k_\mathrm{B}$-Fachen des Logarithmus dieser Zahl
```
Reason: "ihres" can point to the partition function or to the number of states.

**F52** · Where: ch26_02.tex:123 · Severity: suggestion · Pattern: A
Now:
```tex
(Abschnitt~\ref{sec-ch25-transrot}), und die Energie des Gases ist $U=\frac{3}{2}Nk_\mathrm{B}T$
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch25-transrot}). Die Energie des Gases ist $U=\frac{3}{2}Nk_\mathrm{B}T$
```
Reason: ", und" adds a new statement after a formula, a "wobei" clause and a reference.

**F53** · Where: ch26_02.tex:134–135 · Severity: suggestion · Pattern: C
Now:
```tex
gleichgültig, welche Konstante $T^n$
multipliziert,
```
Proposed:
```tex
gleichgültig, mit welcher Konstante $T^n$
multipliziert ist,
```
Reason: subject and object can swap ("welche Konstante" or "$T^n$" multiplies).

**F54** · Where: ch26_02.tex:149–151 · Severity: suggestion · Pattern: A
Now:
```tex
Das Argument des Logarithmus ist die Zahl der
Translationszustände pro Atom bei $p^\circ$, das $q_\mathrm{T}/N$ aus
Abschnitt~\ref{sec-ch25-transrot}, und jeder Faktor darin sagt
```
Proposed:
```tex
Das Argument des Logarithmus ist die Zahl der
Translationszustände pro Atom bei $p^\circ$, also das $q_\mathrm{T}/N$ aus
Abschnitt~\ref{sec-ch25-transrot}. Jeder Faktor darin sagt
```
Reason: apposition plus ", und" chain; the second statement deserves its own sentence.

**F55** · Where: ch26_02.tex:168–169 · Severity: suggestion · Pattern: B
Now:
```tex
aus,
mit $k_\mathrm{B}$, $h$ und $N_\mathrm{A}$, die durch die Definition des SI exakt festgelegt sind.
```
Proposed:
```tex
aus;
$k_\mathrm{B}$, $h$ und $N_\mathrm{A}$ sind durch die Definition des SI exakt festgelegt.
```
Reason: a "mit" tail with a relative clause trails after the closed verb "aus".

**F56** · Where: ch26_02.tex:207–209 · Severity: suggestion · Pattern: B
Now:
```tex
überein wie Argon, Helium mit
\SI{\val{s262-he-S}}{\joule\per\kelvin\per\mole} und Xenon mit
\SI{\val{s262-xe-S}}{\joule\per\kelvin\per\mole}, beide gleich den tabellierten Werten.
```
Proposed:
```tex
überein wie Argon. Für Helium ergeben sich
\SI{\val{s262-he-S}}{\joule\per\kelvin\per\mole}, für Xenon
\SI{\val{s262-xe-S}}{\joule\per\kelvin\per\mole}, beide gleich den tabellierten Werten.
```
Reason: the values trail after the verb as verbless "Helium mit …" phrases.

**F57** · Where: ch26_02.tex:218–219 · Severity: suggestion · Pattern: E
Now:
```tex
Die Sackur-Tetrode-Gleichung gilt, wie jedes auf $Q=q^N/N!$ aufgebaute Ergebnis, nur, solange jedes
Atom viele Translationszustände hat, also $k_\mathrm{B}T/(p\Lambda^3)\gg1$, sodass
```
Proposed:
```tex
Wie jedes auf $Q=q^N/N!$ aufgebaute Ergebnis gilt die Sackur-Tetrode-Gleichung nur, solange jedes
Atom viele Translationszustände hat, also solange $k_\mathrm{B}T/(p\Lambda^3)\gg1$ ist, sodass
```
Reason: "gilt, wie …, nur, solange" chops the clause into four pieces.

**F58** · Where: ch26_02.tex:233 · Severity: suggestion · Pattern: A
Now:
```tex
beide Korrekturen senken die Entropie, dies ist also eine obere Abschätzung.
```
Proposed:
```tex
beide Korrekturen senken die Entropie. Der berechnete Wert ist also eine obere Abschätzung.
```
Reason: comma splice, and "dies" has no clear referent.

**F59** · Where: ch26_02.tex:252–256 · Severity: should-fix · Pattern: G
Now:
```tex
Für eine Schwingung mit $q_\mathrm{V}=1/(1-\mathrm{e}^{-\Theta_\mathrm{V}/T})$
(Abschnitt~\ref{sec-ch25-partition}, Energien von $v=0$ an gemessen) und der molaren Energie
$R\Theta_\mathrm{V}/(\mathrm{e}^{\Theta_\mathrm{V}/T}-1)$ (Abschnitt~\ref{sec-ch25-energy}) liefert
jede Normalschwingung nach Division der Energie durch $T$ und mit $\ln[1/(1-x)]=-\ln(1-x)$ den
Beitrag
```
Proposed:
```tex
Für eine Schwingung ist $q_\mathrm{V}=1/(1-\mathrm{e}^{-\Theta_\mathrm{V}/T})$
(Abschnitt~\ref{sec-ch25-partition}, Energien von $v=0$ an gemessen), und ihre molare Energie beträgt
$R\Theta_\mathrm{V}/(\mathrm{e}^{\Theta_\mathrm{V}/T}-1)$ (Abschnitt~\ref{sec-ch25-energy}). Teilen wir
die Energie durch $T$ und verwenden $\ln[1/(1-x)]=-\ln(1-x)$, so liefert jede Normalschwingung den
Beitrag
```
Reason: 30 words and two formulas before the verb, then "nach Division" (§3: no long prefield, verbs over nouns).

**F60** · Where: ch26_02.tex:267–268 · Severity: suggestion · Pattern: C
Now:
```tex
$\Theta_\mathrm{V}$ aus der harmonischen Wellenzahl, wie Kapitel~25, das das Molekül als starren
Rotor und harmonischen Oszillator behandelt.
```
Proposed:
```tex
$\Theta_\mathrm{V}$ aus der harmonischen Wellenzahl; wie Kapitel~25 behandeln wir das Molekül als starren
Rotor und harmonischen Oszillator.
```
Reason: "das das" (OS's P3 pattern), and "wie Kapitel 25" has no verb of its own.

**F61** · Where: ch26_02.tex:324–325 · Severity: suggestion · Pattern: B
Now:
```tex
die des tiefsten Schwingungsniveaus, die einzige
  tabellierte.
```
Proposed:
```tex
die des tiefsten Schwingungsniveaus; nur sie ist
  tabelliert.
```
Reason: trailing apposition; ", die einzige" first reads as a relative clause.

**F62** · Where: ch26_02.tex:338–339 · Severity: should-fix · Pattern: E
Now:
```tex
\textit{Manche Studierende erwarten, dass der größte Teil der Entropie eines Gases aus Molekülen in
Rotation und Schwingung steckt, weil das die Bewegungen sind, die Atomen fehlen.}
```
Proposed:
```tex
\textit{Manche Studierende erwarten, dass bei einem Gas aus Molekülen der größte Teil der Entropie in
Rotation und Schwingung steckt, weil Atomen diese Bewegungen fehlen.}
```
Reason: garden path: "aus Molekülen in Rotation und Schwingung" first reads as "of molecules in rotation and vibration".

**F63** · Where: ch26_02.tex:354–355 · Severity: suggestion · Pattern: B
Now:
```tex
Ein Gas hat nun zwei Entropien, die sich vergleichen lassen, eine aus seinen molekularen Niveaus
gezählt und eine aus Wärmekapazitäten aufgebaut,
```
Proposed:
```tex
Ein Gas hat nun zwei Entropien, die sich vergleichen lassen: eine aus seinen molekularen Niveaus
gezählt, die andere aus Wärmekapazitäten aufgebaut,
```
Reason: the two entropies trail as a comma apposition after a relative clause.

**F64** · Where: ch26_02.tex:359 · Severity: suggestion · Pattern: B
Now:
```tex
jede geteilt durch die Temperatur ihres Übergangs, alle getrennt gemessen.
```
Proposed:
```tex
jede geteilt durch die Temperatur ihres Übergangs; alle diese Größen werden getrennt gemessen.
```
Reason: the English absolute "all measured separately" trails without a verb.

**F65** · Where: ch26_02.tex:371–374 · Severity: should-fix · Pattern: E
Now:
```tex
Im Jahr 1932 bauten Clayton und Giauque sie aus den von ihnen gemessenen Wärmekapazitäten von festem und
flüssigem Kohlenstoffmonoxid und dessen Umwandlungsenthalpien bis zum Siedepunkt auf und fanden sie
um \SI{\val{s262-co-res}}{\joule\per\kelvin\per\mole} kleiner als die statistische Entropie des
Gases bei dieser Temperatur
```
Proposed:
```tex
Im Jahr 1932 bauten Clayton und Giauque sie bis zum Siedepunkt auf, aus den von ihnen gemessenen Wärmekapazitäten von festem und
flüssigem Kohlenstoffmonoxid und aus dessen Umwandlungsenthalpien. Der so erhaltene Wert lag
um \SI{\val{s262-co-res}}{\joule\per\kelvin\per\mole} unter der statistischen Entropie des
Gases bei dieser Temperatur
```
Reason: "bauten … auf" spans 20 words; "fanden sie … kleiner" adds a second "sie" for the same entropy.

**F66** · Where: ch26_02.tex:377–379 · Severity: suggestion · Pattern: C
Now:
```tex
Ein Kristall, in dem sich benachbarte Moleküle
auszurichten begonnen hatten, bevor sie die Fähigkeit verloren, sich zu drehen, behielte weniger als
$R\ln2$, und das ist wahrscheinlich geschehen.
```
Proposed:
```tex
Hatten sich benachbarte Moleküle
auszurichten begonnen, bevor sie die Fähigkeit verloren, sich zu drehen, so behielte der Kristall weniger als
$R\ln2$; das ist wahrscheinlich geschehen.
```
Reason: two nested subordinate clauses stand between subject and verb.

**F67** · Where: ch26_02.tex:388–390 · Severity: should-fix · Pattern: C
Now:
```tex
Fehlerbalken,
  die für Eis angegebene Unsicherheit (die für Kohlenstoffmonoxid zitierte Quelle nennt keine).
  Gestrichelte Linien, die Abzählungen
```
Proposed:
```tex
Fehlerbalken,
  angegebene Unsicherheit für Eis (die für Kohlenstoffmonoxid zitierte Quelle nennt keine).
  Gestrichelte Linien, Abzählungen
```
Reason: in the legend style "Fehlerbalken, die …" and "Linien, die …" the article reads as a relative pronoun; without it the entries match "Balken, gemessene …".

**F68** · Where: ch26_02.tex:431–432 · Severity: suggestion · Pattern: E
Now:
```tex
bestimmt $q_\mathrm{T}/N$, nicht $q_\mathrm{T}$
selbst, die molare Entropie
```
Proposed:
```tex
hängt die molare Entropie von $q_\mathrm{T}/N$ ab, nicht von $q_\mathrm{T}$
selbst
```
Reason: with a formula as subject, "die molare Entropie" can be read as subject or object.

**F69** · Where: ch26_02.tex:440–441 · Severity: should-fix · Pattern: C
Now:
```tex
Die Gleichung machte deshalb eine Vorhersage, die das
Experiment prüfen konnte.
```
Proposed:
```tex
Die Gleichung machte deshalb eine Vorhersage, die sich
experimentell prüfen ließ.
```
Reason: "die das Experiment prüfen konnte" reads either way (the prediction tests the experiment); OS's pronoun rule.

**F70** · Where: ch26_02.tex:452 · Severity: should-fix · Pattern: E
Now:
```tex
wollten Einstein und Paul Ehrenfest ihn besuchen
```
Proposed:
```tex
wollten Einstein und Paul Ehrenfest Tetrode besuchen
```
Reason: the nearest masculine noun is Casimir; "ihn" means Tetrode.

**F71** · Where: ch26_02.tex:454–455 · Severity: should-fix · Pattern: E
Now:
```tex
in dem Tetrode Ehrenfest
schrieb
```
Proposed:
```tex
in dem Tetrode an Ehrenfest
schrieb
```
Reason: two bare names: who wrote to whom is open.

### ch26_02_practice.tex

**F72** · Where: ch26_02_practice.tex:20–21 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Berechnen Sie, mit dem Dampf als idealem Gas der molaren Masse
\SI{\val{s262-p3-M}}{\gram\per\mole}, den Translationsanteil
```
Proposed:
```tex
(a) Behandeln Sie den Dampf als ideales Gas der molaren Masse
\SI{\val{s262-p3-M}}{\gram\per\mole}, und berechnen Sie den Translationsanteil
```
Reason: the English participle phrase sits between verb and object.

**F73** · Where: ch26_02_practice.tex:36–39 · Severity: should-fix · Pattern: C
Now:
```tex
(a) Wie viele
Anordnungen pro Molekül wären das, wenn diese Nullpunktsentropie von einem Kristall stammte, in dem
jedes Molekül unabhängig von den anderen eine von gleich wahrscheinlichen Anordnungen, deren Zahl für alle Moleküle dieselbe ist,
eingenommen hätte?
```
Proposed:
```tex
(a) Angenommen,
diese Nullpunktsentropie stammte von einem Kristall, in dem
jedes Molekül unabhängig von den anderen eine von jeweils gleich vielen, gleich wahrscheinlichen Anordnungen
eingenommen hätte. Wie viele Anordnungen pro Molekül wären das?
```
Reason: three nested clauses ("wenn … in dem … deren") before the final verb; the condition goes first, the question last.

### ch26_02_solutions.tex

**F74** · Where: ch26_02_solutions.tex:24–25 · Severity: should-fix · Pattern: B
Now:
```tex
Beide Wege zählen dasselbe, die Zustände,
die verloren gehen
```
Proposed:
```tex
Beide Wege zählen dasselbe: die Zustände,
die verloren gehen
```
Reason: ", die Zustände, die" first reads as a relative clause on "dasselbe".

**F75** · Where: ch26_02_solutions.tex:80 · Severity: suggestion · Pattern: E
Now:
```tex
Wegen dieselben, also ergäbe er
```
Proposed:
```tex
Wegen dieselben. Der kalorimetrische Weg ergäbe also
```
Reason: "er" reaches back over a plural clause to "der kalorimetrische Weg".

**F76** · Where: ch26_02_solutions.tex:103 · Severity: should-fix · Pattern: C
Now:
```tex
die tiefste, die der Deformationsschwingung, hat
```
Proposed:
```tex
die tiefste, nämlich die der Deformationsschwingung, hat
```
Reason: garden path: "die der Deformationsschwingung" first reads as a relative clause.

**F77** · Where: ch26_02_solutions.tex:114–115 · Severity: suggestion · Pattern: D
Now:
```tex
die beiden Abzählungen liegen viel enger beieinander, als die
Unsicherheit der Messung beträgt.
```
Proposed:
```tex
der Unterschied der beiden Abzählungen ist viel kleiner als die
Unsicherheit der Messung.
```
Reason: "enger beieinander, als die Unsicherheit beträgt" compares a distance with a verb clause; German compares the two quantities.

**F78** · Where: ch26_02_solutions.tex:128–130 · Severity: suggestion · Pattern: E
Now:
```tex
Die
Translation liefert davon \SI{\val{s262-c2-dT}}{\joule\per\kelvin\per\mole}, aus der größeren
Masse, und die Rotation \SI{\val{s262-c2-dR}}{\joule\per\kelvin\per\mole}.
```
Proposed:
```tex
Davon
liefert die Translation wegen der größeren Masse \SI{\val{s262-c2-dT}}{\joule\per\kelvin\per\mole},
die Rotation \SI{\val{s262-c2-dR}}{\joule\per\kelvin\per\mole}.
```
Reason: the cause "aus der größeren Masse" is inserted between two values as an English aside.

### ch26_03.tex

**F79** · Where: ch26_03.tex:8–9 · Severity: suggestion · Pattern: C
Now:
```tex
Ioddampf, der in einem Quarzkolben eingeschlossen und bei einem Druck von \SI{\val{s263-p0}}{\bar} auf \SI{\val{s263-en-T}}{\kelvin} erhitzt wurde,
ist zu einem Gemisch aus Molekülen und Atomen geworden,
```
Proposed:
```tex
Schließt man Ioddampf in einen Quarzkolben ein und erhitzt ihn bei einem Druck von \SI{\val{s263-p0}}{\bar} auf \SI{\val{s263-en-T}}{\kelvin},
so wird er zu einem Gemisch aus Molekülen und Atomen,
```
Reason: an 18-word relative clause with two values stands between subject and verb.

**F80** · Where: ch26_03.tex:19–20 · Severity: should-fix · Pattern: D
Now:
```tex
folgt daraus. In
$\Delta_\mathrm{r}G^\circ=-RT\ln K$ eingesetzt, machen die freien Enthalpien der Gase aus $K$ das Produkt aus
```
Proposed:
```tex
folgt daraus. Setzen wir die freien Enthalpien der Gase in
$\Delta_\mathrm{r}G^\circ=-RT\ln K$ ein, so wird $K$ zum Produkt aus
```
Reason: preposed English participle ("Inserted into …") and "machen … aus K das Produkt" (calque of "make K a …").

**F81** · Where: ch26_03.tex:43–44 · Severity: suggestion · Pattern: B
Now:
```tex
und $A$ nähert sich der Energie dieses Zustands, auf
dieser Skala null.
```
Proposed:
```tex
und $A$ nähert sich der Energie dieses Zustands, die auf
dieser Skala null ist.
```
Reason: verbless trailing apposition with a value.

**F82** · Where: ch26_03.tex:52–53 · Severity: suggestion · Pattern: C
Now:
```tex
ist er der Boden des Kastens (Abschnitt~\ref{sec-ch25-transrot}), der sich nicht mit den Wänden
bewegt.
```
Proposed:
```tex
ist er der Boden des Kastens (Abschnitt~\ref{sec-ch25-transrot}), und dieser Boden bewegt sich nicht
mit den Wänden.
```
Reason: "der" after the reference can point to "Boden" or "Kasten"; only the bottom stays put.

**F83** · Where: ch26_03.tex:84–85 · Severity: should-fix · Pattern: B
Now:
```tex
Der Quotient $q/N$ hängt von der Gasmenge nur über das Volumen pro Molekül ab,
$V/N=k_\mathrm{B}T/p$, das in den Translationsfaktor eingeht.
```
Proposed:
```tex
Der Quotient $q/N$ hängt von der Gasmenge nur über das Volumen pro Molekül $V/N=k_\mathrm{B}T/p$ ab;
dieses Volumen geht in den Translationsfaktor ein.
```
Reason: the formula stands after the verb (§3c), and "das" can point to "Volumen" or "Molekül".

**F84** · Where: ch26_03.tex:90 · Severity: suggestion · Pattern: G
Now:
```tex
Division von $G$ durch $n$ ergibt, da $Nk_\mathrm{B}=nR$ ist, die molare freie Enthalpie des Gases
```
Proposed:
```tex
Teilen wir $G$ durch $n$ und beachten $Nk_\mathrm{B}=nR$, so erhalten wir die molare freie Enthalpie des Gases
```
Reason: nominal subject "Division von …" with a "da" clause inserted between verb and object.

**F85** · Where: ch26_03.tex:99–100 · Severity: should-fix · Pattern: B
Now:
```tex
die freie Enthalpie bezogen auf die Energie dieses Niveaus an, die molare
innere Energie bei $T=0$.
```
Proposed:
```tex
die freie Enthalpie bezogen auf die Energie dieses Niveaus an, das heißt auf die molare
innere Energie bei $T=0$.
```
Reason: after the closed verb "an", ", die molare innere Energie" reads as a relative clause.

**F86** · Where: ch26_03.tex:105–106 · Severity: should-fix · Pattern: E
Now:
```tex
hier kehrt sie zurück,
und zwar
```
Proposed:
```tex
hier kehrt diese Energie zurück,
und zwar
```
Reason: "sie" can point to the vibrational partition function, the subject of the same sentence.

**F87** · Where: ch26_03.tex:108–109 · Severity: should-fix · Pattern: B
Now:
```tex
Die molare freie Standardenthalpie aus Abschnitt~\ref{sec-ch05-gtp} hat nun einen Wert,
Gl.~\ref{eq-ch26-equ-Gm}.
```
Proposed:
```tex
Für die molare freie Standardenthalpie aus Abschnitt~\ref{sec-ch05-gtp} liefert
Gl.~\ref{eq-ch26-equ-Gm} nun einen Wert.
```
Reason: an equation number as trailing apposition to "Wert" does not parse in German.

**F88** · Where: ch26_03.tex:124–125 · Severity: suggestion · Pattern: B
Now:
```tex
Zustände, die für jedes Molekül thermisch erreichbar sind, fast alle davon Translationszustände. Es
ergibt
```
Proposed:
```tex
Zustände, die für jedes Molekül thermisch erreichbar sind; fast alle davon sind Translationszustände. Das
Produkt ergibt
```
Reason: verbless absolute phrase, after which "Es" no longer finds "Produkt".

**F89** · Where: ch26_03.tex:148–151 · Severity: should-fix · Pattern: B
Now:
```tex
Die freie Standardreaktionsenthalpie ist die Summe der molaren freien Standardenthalpien, gewichtet
mit den stöchiometrischen Koeffizienten, die für Reaktanten negativ sind,
$\Delta_\mathrm{r}G^\circ=\sum_\mathrm{B}\nu_\mathrm{B}G_\mathrm{m}^\circ(\mathrm{B})$, wie in
Gl.~\ref{eq-ch05-gib-rg}.
```
Proposed:
```tex
Die freie Standardreaktionsenthalpie
$\Delta_\mathrm{r}G^\circ=\sum_\mathrm{B}\nu_\mathrm{B}G_\mathrm{m}^\circ(\mathrm{B})$ ist die Summe der molaren freien Standardenthalpien, gewichtet
mit den stöchiometrischen Koeffizienten, die für Reaktanten negativ sind
(Gl.~\ref{eq-ch05-gib-rg}).
```
Reason: the defining formula trails after a participle and a relative clause; it belongs to its noun (§3c).

**F90** · Where: ch26_03.tex:159–160 · Severity: should-fix · Pattern: B
Now:
```tex
molaren Energien der tiefsten Niveaus ist, Produkte minus Reaktanten, jede von einem gemeinsamen
Nullpunkt aus gemessen, etwa von getrennten, ruhenden Atomen. Sie ist die Standardreaktionsenthalpie
```
Proposed:
```tex
molaren Energien der tiefsten Niveaus (Produkte minus Reaktanten) ist; jede dieser Energien wird von einem gemeinsamen
Nullpunkt aus gemessen, etwa von getrennten, ruhenden Atomen. Diese Differenz ist die Standardreaktionsenthalpie
```
Reason: two absolute phrases trail after "ist"; the next "Sie" would then point to the energies, so it is named.

**F91** · Where: ch26_03.tex:202–204 · Severity: suggestion · Pattern: B
Now:
```tex
^{\Delta\nu_\mathrm{g}}$, mit
$\Delta\nu_\mathrm{g}$ als der Summe der stöchiometrischen Koeffizienten der Gase, und eine andere
Wahl
```
Proposed:
```tex
^{\Delta\nu_\mathrm{g}}$, wobei
$\Delta\nu_\mathrm{g}$ die Summe der stöchiometrischen Koeffizienten der Gase ist; eine andere
Wahl
```
Reason: "mit … als der Summe" renders "with … the sum"; German defines the symbol with "wobei".

**F92** · Where: ch26_03.tex:204–205 · Severity: suggestion · Pattern: C
Now:
```tex
die
Abschnitt~\ref{sec-ch08-constant} für die thermodynamische Konstante gefunden hat,
```
Proposed:
```tex
die wir in
Abschnitt~\ref{sec-ch08-constant} für die thermodynamische Konstante gefunden haben,
```
Reason: before an article-less "Abschnitt" the relative "die" can be read as subject.

**F93** · Where: ch26_03.tex:227–228 · Severity: suggestion · Pattern: C
Now:
```tex
wie sie
Abschnitt~\ref{sec-ch25-partition} für $\mathrm{I_2}$ gefunden hat.
```
Proposed:
```tex
wie wir sie in
Abschnitt~\ref{sec-ch25-partition} für $\mathrm{I_2}$ gefunden haben.
```
Reason: same subject–object ambiguity as F92.

**F94** · Where: ch26_03.tex:284–285 · Severity: suggestion · Pattern: B
Now:
```tex
$, auf \val{s263-dec}~$\mathrm{kJ\,mol^{-1}}$ genau
angegeben, weil sie in einem Exponenten steht.
```
Proposed:
```tex
$; wir geben sie auf \val{s263-dec}~$\mathrm{kJ\,mol^{-1}}$ genau
an, weil sie in einem Exponenten steht.
```
Reason: participle tail after the result.

**F95** · Where: ch26_03.tex:314–315 · Severity: should-fix · Pattern: E
Now:
```tex
fällt, und die beiden treffen sich, sodass
$K=1$ ist, nahe \SI{\val{s263-k1-T}}{\kelvin}, wo auch die tabellierte Konstante 1 erreicht.
```
Proposed:
```tex
fällt. Nahe \SI{\val{s263-k1-T}}{\kelvin} treffen sich die beiden, sodass
$K=1$ ist; dort erreicht auch die tabellierte Konstante 1.
```
Reason: the temperature, the point of the sentence, trails after "ist" and is then picked up by "wo".

**F96** · Where: ch26_03.tex:317–318 · Severity: should-fix · Pattern: C
Now:
```tex
; die
Zustände, die die freien Atome gewinnen, bezahlen dafür.
```
Proposed:
```tex
; dafür
bezahlen die von den freien Atomen gewonnenen Zustände.
```
Reason: "die die freien Atome gewinnen" reads either way (states gain atoms, atoms gain states); OS's pronoun rule.

**F97** · Where: ch26_03.tex:325–326 · Severity: suggestion · Pattern: E
Now:
```tex
nur Näherungen sind; seine
Schwingungsniveaus
```
Proposed:
```tex
nur Näherungen sind; die
Schwingungsniveaus des Moleküls
```
Reason: "seine" can point to the oscillator or the rotor as well as to $\mathrm{I_2}$.

**F98** · Where: ch26_03.tex:382 · Severity: suggestion · Pattern: A
Now:
```tex
HD und $\mathrm{D_2}$, und zwei HD liegen höher
```
Proposed:
```tex
HD und $\mathrm{D_2}$. Zwei HD liegen höher
```
Reason: ", und … , und zwar" chain; the comparison is a new statement.

**F99** · Where: ch26_03.tex:392–394 · Severity: suggestion · Pattern: B
Now:
```tex
Es ist eine kleine Differenz großer
Zahlen, \val{s263-x-zpepct}\,\% der Nullpunktsenergie von $\mathrm{H_2}$, und die harmonische
Abschätzung, \SI{\val{s263-x-harm}}{\per\centi\metre}, erfasst bereits fast alles davon.
```
Proposed:
```tex
Der Überschuss ist eine kleine Differenz großer
Zahlen (\val{s263-x-zpepct}\,\% der Nullpunktsenergie von $\mathrm{H_2}$); die harmonische
Abschätzung von \SI{\val{s263-x-harm}}{\per\centi\metre} erfasst bereits fast alles davon.
```
Reason: two appositions with values, and "Es" for the excess two sentences back.

**F100** · Where: ch26_03.tex:407–409 · Severity: suggestion · Pattern: B
Now:
```tex
Die Messwerte liegen zwischen \val{s263-x-Kmlo} und \val{s263-x-Kmhi}, mit einem Mittelwert
von \val{s263-x-Kmean}, in guter Übereinstimmung mit dem für diese
Temperatur berechneten Wert \val{s263-x-KTm}.
```
Proposed:
```tex
Die Messwerte liegen zwischen \val{s263-x-Kmlo} und \val{s263-x-Kmhi}; ihr Mittelwert
\val{s263-x-Kmean} stimmt gut mit dem für diese
Temperatur berechneten Wert \val{s263-x-KTm} überein.
```
Reason: the comparison, the result of the paragraph, hangs as the second of two trailing phrases.

**F101** · Where: ch26_03.tex:419 · Severity: should-fix · Pattern: A
Now:
```tex
Molekül es gehört, und auf beiden Seiten stehen dieselben Atome, sodass
```
Proposed:
```tex
Molekül es gehört. Auf beiden Seiten stehen dieselben Atome, sodass
```
Reason: a 45-word sentence; after "gleichgültig, zu welchem Molekül es gehört" the ", und" starts a new argument.

**F102** · Where: ch26_03.tex:444–445 · Severity: suggestion · Pattern: B
Now:
```tex
treibt den
Austausch, $\Delta_\mathrm{r}S^\circ
```
Proposed:
```tex
treibt den
Austausch: $\Delta_\mathrm{r}S^\circ
```
Reason: the formula follows the object as an apposition; a colon marks it as the consequence.

**F103** · Where: ch26_03.tex:462–463 · Severity: suggestion · Pattern: D
Now:
```tex
Molekül mit derselben Rotationskonstante, und zwei HD-Moleküle tragen gegenüber $\mathrm{H_2}$ und
$\mathrm{D_2}$ einen Faktor 4.
```
Proposed:
```tex
Molekül mit derselben Rotationskonstante. Zwei HD-Moleküle bringen gegenüber $\mathrm{H_2}$ und
$\mathrm{D_2}$ einen Faktor 4 ein.
```
Reason: "tragen einen Faktor" renders "carry a factor"; the sentence is the third ", und" link.

**F104** · Where: ch26_03.tex:481–484 · Severity: should-fix · Pattern: B
Now:
```tex
Die molare Standardzustandssumme enthält
einen Faktor $T$ mehr, über das Volumen $k_\mathrm{B}T/p^\circ$ in ihrem Translationsanteil, und
$\mathrm{d}\ln T/\mathrm{d}T=1/T$ (Abschnitt~\ref{sec-ch26-entropy}) fügt pro Molekül
$k_\mathrm{B}T$ hinzu, das $pV$ des Gases.
```
Proposed:
```tex
Die molare Standardzustandssumme enthält
über das Volumen $k_\mathrm{B}T/p^\circ$ in ihrem Translationsanteil einen Faktor $T$ mehr. Wegen
$\mathrm{d}\ln T/\mathrm{d}T=1/T$ (Abschnitt~\ref{sec-ch26-entropy}) fügt dieser Faktor pro Molekül
$k_\mathrm{B}T$ hinzu, also das $pV$ des Gases.
```
Reason: the source of the factor trails after the clause, a formula becomes a grammatical subject, and the result ends in an apposition.

**F105** · Where: ch26_03.tex:506–507 · Severity: should-fix · Pattern: B
Now:
```tex
pro Kelvin,
der steile Anstieg in Abbildung~\ref{fig-ch26-equ-iodine}.
```
Proposed:
```tex
pro Kelvin;
das ist der steile Anstieg in Abbildung~\ref{fig-ch26-equ-iodine}.
```
Reason: ", der steile Anstieg" reads as a relative clause on "Kelvin".

**F106** · Where: ch26_03.tex:514–515 · Severity: should-fix · Pattern: E
Now:
```tex
von ihrem durch die Symmetriezahlen
bestimmten Wert um Massenfaktoren ab, die
```
Proposed:
```tex
von ihrem durch die Symmetriezahlen
bestimmten Wert ab, und zwar um Massenfaktoren, die
```
Reason: the second "und um einen Nullpunktsterm" comes after the verb bracket "weicht … ab" has closed.

**F107** · Where: ch26_03.tex:522–524 · Severity: should-fix · Pattern: E
Now:
```tex
übertrifft dieses Verhältnis das des Wassers um etwa
\val{s263-ip-enr} Promille, bei \SI{\val{s263-ip-th}}{\degreeCelsius}
(\SI{\val{s263-ip-T}}{\kelvin}).
```
Proposed:
```tex
übertrifft dieses Verhältnis bei \SI{\val{s263-ip-th}}{\degreeCelsius}
(\SI{\val{s263-ip-T}}{\kelvin}) das des Wassers um etwa
\val{s263-ip-enr} Promille.
```
Reason: the condition (temperature) trails after the result; German puts the frame first and the value last.

**F108** · Where: ch26_03.tex:527–528 · Severity: suggestion · Pattern: F
Now:
```tex
obwohl sich viele von
ihnen mit nahezu derselben Steigung mit der Temperatur ändern.
```
Proposed:
```tex
obwohl viele von
ihnen nahezu dieselbe Temperaturabhängigkeit haben.
```
Reason: "mit … mit" twice in one clause.

### ch26_03_practice.tex

**F109** · Where: ch26_03_practice.tex:23–28 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Berechnen
Sie $K$ für $\mathrm{Cl_2(g)}\rightleftharpoons2\,\mathrm{Cl(g)}$ bei dieser Temperatur, mit der
Masse des Atoms, \val{s263-p3-mCl}~u, mit $\tilde{B}_\mathrm{e}=\SI{\val{s263-p3-Be}}{\per\centi\metre}$
und $\tilde{\nu}_\mathrm{e}=\SI{\val{s263-p3-we}}{\per\centi\metre}$ für $\mathrm{Cl_2}$, mit dem
Niveau ${}^2\mathrm{P}_{1/2}$ des Atoms, das \SI{\val{s263-p3-split}}{\per\centi\metre} über seinem
Grundniveau ${}^2\mathrm{P}_{3/2}$ liegt, und mit der Standardbildungsenthalpie
```
Proposed:
```tex
(a) Berechnen
Sie $K$ für $\mathrm{Cl_2(g)}\rightleftharpoons2\,\mathrm{Cl(g)}$ bei dieser Temperatur. Verwenden Sie die
Masse \val{s263-p3-mCl}~u des Atoms, $\tilde{B}_\mathrm{e}=\SI{\val{s263-p3-Be}}{\per\centi\metre}$
und $\tilde{\nu}_\mathrm{e}=\SI{\val{s263-p3-we}}{\per\centi\metre}$ für $\mathrm{Cl_2}$, das
Niveau ${}^2\mathrm{P}_{1/2}$ des Atoms \SI{\val{s263-p3-split}}{\per\centi\metre} über dem
Grundniveau ${}^2\mathrm{P}_{3/2}$ sowie die Standardbildungsenthalpie
```
Reason: four "mit" phrases trail after the task, and "das" can point to "Niveau" or "Atom".

**F110** · Where: ch26_03_practice.tex:64–65 · Severity: suggestion · Pattern: C
Now:
```tex
$\tilde{B}=\SI{\val{s263-c2-B}}{\per\centi\metre}$, die Sie über die reduzierte Masse auf die
anderen Moleküle umrechnen, mit den Atommassen \val{s263-c2-m16}~u und \val{s263-c2-m18}~u.
```
Proposed:
```tex
$\tilde{B}=\SI{\val{s263-c2-B}}{\per\centi\metre}$; rechnen Sie diese Konstanten mit den Atommassen
\val{s263-c2-m16}~u und \val{s263-c2-m18}~u über die reduzierte Masse auf die anderen Moleküle um.
```
Reason: "die Sie … umrechnen" (plural verb) can be read with either as subject, and a "mit" tail follows.

### ch26_03_solutions.tex

**F111** · Where: ch26_03_solutions.tex:33 · Severity: suggestion · Pattern: D
Now:
```tex
${}=\SI{\val{s263-p2-Gt}}{\kilo\joule\per\mole}$, in Übereinstimmung im Rahmen der Rundung.
```
Proposed:
```tex
${}=\SI{\val{s263-p2-Gt}}{\kilo\joule\per\mole}$; beide Werte stimmen im Rahmen der Rundung überein.
```
Reason: "in Übereinstimmung im Rahmen" stacks two nominal phrases from "in agreement within".

**F112** · Where: ch26_03_solutions.tex:67 · Severity: should-fix · Pattern: C
Now:
```tex
sind Zustände, die die Atome besetzen können, und wer sie weglässt,
```
Proposed:
```tex
stehen den Atomen zur Verfügung; wer sie weglässt,
```
Reason: "Zustände, die die Atome besetzen können" reads either way (states occupy atoms); OS's pronoun rule.

**F113** · Where: ch26_03_solutions.tex:138 · Severity: suggestion · Pattern: B
Now:
```tex
$m=\val{s263-c2-m}\,\%$, auf drei Stellen dasselbe wie bei zufälliger Paarung,
```
Proposed:
```tex
$m=\val{s263-c2-m}\,\%$; das ist auf drei Stellen derselbe Wert wie bei zufälliger Paarung,
```
Reason: verbless comparison trailing after the result.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 2 | 6 | 8 |
| B trailing appositions, formulas or values misplaced (§3c) | 17 | 23 | 40 |
| C nested relatives, participle chains, ambiguous relative pronouns | 11 | 12 | 23 |
| D calques | 3 | 7 | 10 |
| E English information order, unclear pronoun reference | 13 | 15 | 28 |
| F same stem twice | 0 | 1 | 1 |
| G nominal style | 2 | 1 | 3 |
| **Total** | **48** | **65** | **113** |

By file: opener 1; 26.1 section 35, practice 5; 26.2 section 30, practice 2, solutions 5; 26.3 section 30,
practice 2, solutions 3 (26.1 solutions: none).

Paragraphs: 153 units (prose blocks of the three sections and the opener, each figure caption, table and box
block, and each practice item and solution counted once; counted by script). 37 contain at least one should-fix:
**24.2 %**. With suggestions, 81 units (52.9 %) carry a flag.

Not flagged on purpose: short relatives that read normally ("die sich", "deren Mittelpunkte"), the legend style
"durchgezogene Linie, berechnet …" where no article follows the comma, the semicolon lists of decimal values
("a; b und c"), which are a book-wide convention, the book's "wir"/"Sie" register, locked terms, and the many
sentences that are merely phrased differently from how I would phrase them. Passed on, not counted: "ausgeschlossenes
Volumen" in `ch26_01.tex:385` and `ch26_03_solutions.tex:15` where the term base locks "Eigenvolumen" (with
"ausgeschlossenes Volumen" only once at the definition); that is a term question for the language checker.

## Verdict

Chapter 26 is correct German with the locked terms used consistently, and its derivations, Math notes and
worked-example arithmetic read naturally. To a German professor of physical chemistry the argumentative prose
still reads like a careful translation in about one paragraph in four, more often than Chapter 10 (one in six).
The dominant fault is again English placement of appositions, formulas and values after the verb (§3c, 40 of
113 flags), followed by English information order (28) and relative or participle constructions (23); a new
weight in this chapter is the ambiguous pronoun, above all a relative "die" before an article-less "Abschnitt"
or between two plural nouns ("die die freien Atome gewinnen"), which OS's rule of 2026-11-24 now catches. The
stiffness clusters in 26.1 (copies, fluctuations, virial coefficient) and 26.3 (free energy, $K$) and in the long
practice statements.

## For OS

Every proposed rewrite was checked against `book/src/ch26_*.tex`; each keeps all statements, conditions, signs
and numbers. Three judgment calls for OS:

1. F3: "ein reales Gas" for the English "a real gas" (an actual gas, as opposed to one molecule in a bath). In this
   book "reales Gas" is the term for a non-ideal gas, so I propose "ein wirkliches Gas"; "ein tatsächliches Gas"
   would do as well.
2. F39: the English leaves open whether "$B^*$ depends on the temperature only through $T^*$" is given or is part
   of what the student shows. The rewrite keeps the present German reading (given). If OS wants it as a task:
   "…, und zeigen Sie, dass $B^*$ … nur über $T^*$ von der Temperatur abhängt."
3. F67: the figure legends use "Name, Beschreibung" book-wide. The rewrite drops the article only where "die"
   after the comma reads as a relative pronoun; switching legends to a colon would be a book-wide decision.

Connectives added for clarity, none of which changes content: "also" (F13, F47, F54), "das heißt" (F85),
"nämlich" (F76), "dort" (F7, F95), "damit" (F15, F18, F40), "zusätzlich" (F42, for the English "added").
