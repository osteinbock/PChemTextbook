# Fluency flags, Chapter 12 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md`, `translations/de/checks/ch10/fluency_sample_os.md` (the pronoun lesson),
  CLAUDE.md rules 1–3; format model `translations/de/checks/ch10/fluency_flags.md`
- Files read (German first, as they stand in the working copy on 2026-11-24; English only afterward to confirm
  meaning): `translations/de/src/ch12_opener.tex`, `ch12_01.tex`, `ch12_02.tex`, `ch12_01_practice.tex`,
  `ch12_02_practice.tex`, `ch12_01_solutions.tex`, `ch12_02_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact substring that occurs exactly once in its file (checked by a Python script on
  2026-11-24, all flags pass). Every macro, `\val`, `\SI`, `\ref`, `\label`, `\term` and math is kept; no number is
  typed. No proposal leaves a relative pronoun that can point to two nouns or be read as subject or object.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains and ambiguous relative pronouns; (D) calques;
  (E) English information order; (F) the same stem twice; (G) nominal style.

## Flags

### ch12_opener.tex

**F1** · Where: ch12_opener.tex:7–8 · Severity: suggestion · Pattern: D
Now:
```tex
ungeordnete Bewegung der Moleküle lässt ein Gas dem Strömen Widerstand leisten und Wärme leiten, und
sie begrenzt die Geschwindigkeit,
```
Proposed:
```tex
ungeordnete Bewegung der Moleküle erzeugt die innere Reibung eines Gases und seine Wärmeleitung. Sie
begrenzt außerdem die Geschwindigkeit,
```
Reason: "dem Strömen Widerstand leisten" renders "resist flow" word for word; "innere Reibung" is the book's own word (12.1 key idea).

### ch12_01.tex

**F2** · Where: ch12_01.tex:6–7 · Severity: suggestion · Pattern: C
Now:
```tex
Gradienten proportional sind, weil Moleküle das, was sie mitbringen, etwa eine mittlere freie
Weglänge weit tragen, bevor sie es weitergeben.}
```
Proposed:
```tex
Gradienten proportional sind, denn Moleküle tragen das, was sie mitbringen, etwa eine mittlere freie
Weglänge weit, bevor sie es weitergeben.}
```
Reason: four subordinate levels in a row; "denn" puts the verb second and the reader reaches it early.

**F3** · Where: ch12_01.tex:10–11 · Severity: suggestion · Pattern: B
Now:
```tex
Alle drei verhalten sich hier wie ideale Gase, mit derselben Zahl
von Molekülen pro Liter.
```
Proposed:
```tex
Alle drei verhalten sich hier wie ideale Gase und enthalten dieselbe Zahl
von Molekülen pro Liter.
```
Reason: the trailing "mit …" phrase is the English "with the same number"; German gives it a verb.

**F4** · Where: ch12_01.tex:17–18 · Severity: should-fix · Pattern: B
Now:
```tex
folgen demselben Muster, einem Strom proportional zur Steilheit eines Gradienten, und sie haben
eine gemeinsame molekulare Ursache.
```
Proposed:
```tex
folgen demselben Muster: Der Strom ist proportional zur Steilheit eines Gradienten. Zudem haben sie
eine gemeinsame molekulare Ursache.
```
Reason: double dative apposition ("einem Muster, einem Strom proportional …") plus ", und sie": the Chapter 10 F7 pattern.

**F5** · Where: ch12_01.tex:23–24 · Severity: suggestion · Pattern: A
Now:
```tex
$\isotope{15}{N}_2$, und
die markierten Moleküle sind an einem Ende stärker konzentriert.
```
Proposed:
```tex
$\isotope{15}{N}_2$.
Die markierten Moleküle sind an einem Ende stärker konzentriert.
```
Reason: after the inserted example, ", und die markierten Moleküle" starts a second main clause the reader does not expect.

**F6** · Where: ch12_01.tex:32–33 · Severity: should-fix · Pattern: B
Now:
```tex
(engl. \engl{\textit{flux}}), die Stoffmenge von B, die pro Flächen- und Zeiteinheit eine Ebene
durchquert, in $\mathrm{mol\,m^{-2}\,s^{-1}}$.
```
Proposed:
```tex
(engl. \engl{\textit{flux}}) in $\mathrm{mol\,m^{-2}\,s^{-1}}$, also die Stoffmenge von B, die pro
Flächen- und Zeiteinheit eine Ebene durchquert.
```
Reason: the unit trails after the verb of the relative clause, where it reads as belonging to "Ebene" (§3c).

**F7** · Where: ch12_01.tex:33 · Severity: suggestion · Pattern: D
Now:
```tex
Die Messung zeigt, dass sie proportional dazu ist,
```
Proposed:
```tex
Messungen zeigen, dass $J_\mathrm{B}$ proportional dazu ist,
```
Reason: "Die Messung zeigt" renders "is found"; "sie" has three feminine nouns before it.

**F8** · Where: ch12_01.tex:40 · Severity: suggestion · Pattern: B
Now:
```tex
der \term{Diffusionskoeffizient}, in $\mathrm{m^2\,s^{-1}}$, und die Beziehung ist das
```
Proposed:
```tex
der \term{Diffusionskoeffizient} (in $\mathrm{m^2\,s^{-1}}$), und die Beziehung ist das
```
Reason: the unit between commas reads as a separate clause member; in parentheses it stays with its noun.

**F9** · Where: ch12_01.tex:46 · Severity: suggestion · Pattern: B
Now:
```tex
pro Meter entlang $x$ an, in $\mathrm{mol\,m^{-4}}$.
```
Proposed:
```tex
pro Meter entlang $x$ in $\mathrm{mol\,m^{-4}}$ an.
```
Reason: the unit trails after the verb particle "an" (§3c).

**F10** · Where: ch12_01.tex:64–65 · Severity: suggestion · Pattern: B
Now:
```tex
wenn sich ein Gas in einem anderen ausbreitet, mit einem Diffusionskoeffizienten, der von beiden
Gasen abhängt; wir bleiben
```
Proposed:
```tex
wenn sich ein Gas in einem anderen ausbreitet; der Diffusionskoeffizient hängt dann von beiden
Gasen ab. Wir bleiben
```
Reason: "mit einem Diffusionskoeffizienten, der …" hangs after the verb of the "wenn" clause.

**F11** · Where: ch12_01.tex:98–100 · Severity: should-fix · Pattern: C
Now:
```tex
Die pro
Flächen- und Zeiteinheit als Wärme übertragene Energie, die Wärmestromdichte $J_q$, in
$\mathrm{W\,m^{-2}}$, folgt der Beziehung
```
Proposed:
```tex
Die Energie,
die pro Flächen- und Zeiteinheit als Wärme übertragen wird, ist die Wärmestromdichte $J_q$ in
$\mathrm{W\,m^{-2}}$. Sie folgt der Beziehung
```
Reason: a participle chain before the noun, an apposition and a unit in commas, and the verb only after 15 words.

**F12** · Where: ch12_01.tex:105 · Severity: suggestion · Pattern: B
Now:
```tex
wobei $\kappa$ die \term{Wärmeleitfähigkeit} ist, in $\mathrm{W\,m^{-1}\,K^{-1}}$; die Beziehung ist
```
Proposed:
```tex
wobei $\kappa$ die \term{Wärmeleitfähigkeit} in $\mathrm{W\,m^{-1}\,K^{-1}}$ ist; die Beziehung ist
```
Reason: the unit stands after the verb of the "wobei" clause (§3c).

**F13** · Where: ch12_01.tex:117–118 · Severity: suggestion · Pattern: C
Now:
```tex
Gesetz gilt, wenn der Gradient flach ist, sodass sich das Gas über die Strecke, die ein Molekül
zwischen zwei Stößen zurücklegt, wenig ändert.
```
Proposed:
```tex
Gesetz gilt, solange der Gradient flach ist: Über die Strecke, die ein Molekül zwischen zwei Stößen
zurücklegt, ändert sich das Gas wenig.
```
Reason: "sodass" clause with a relative clause inside it pushes "wenig ändert" to the end.

**F14** · Where: ch12_01.tex:127–130 · Severity: should-fix · Pattern: E
Now:
```tex
Die Nettostromdichte ist daher dem Gradienten
proportional und der Strecke $\lambda$, über die die Moleküle ihre Fracht tragen. Sie ist außerdem
ihrer mittleren Geschwindigkeit $\langle v\rangle$ proportional, die festlegt, wie viele von ihnen
pro Sekunde die Ebene durchqueren.
```
Proposed:
```tex
Die Nettostromdichte ist daher proportional zum
Gradienten und zur Strecke $\lambda$, über die die Moleküle ihre Fracht tragen. Außerdem ist sie
proportional zur mittleren Geschwindigkeit $\langle v\rangle$ der Moleküle, denn $\langle v\rangle$ legt fest, wie viele von ihnen
pro Sekunde die Ebene durchqueren.
```
Reason: "der Strecke" trails after "proportional"; "Sie ist … ihrer mittleren Geschwindigkeit" first reads as the flux's own speed.

**F15** · Where: ch12_01.tex:154 · Severity: suggestion · Pattern: A
Now:
```tex
Moleküle, wobei $N/V$ die Teilchendichte ist, und ein Sechstel davon fliegt nach oben.
```
Proposed:
```tex
Moleküle, wobei $N/V$ die Teilchendichte ist. Ein Sechstel davon fliegt nach oben.
```
Reason: ", und" after a "wobei" clause first reads as part of that clause.

**F16** · Where: ch12_01.tex:158–159 · Severity: should-fix · Pattern: B
Now:
```tex
Jedes Molekül trägt den Wert von $Q$ von seinem letzten Stoß mit, in der Entfernung $\lambda$ von der
Ebene.
```
Proposed:
```tex
Jedes Molekül hatte seinen letzten Stoß in der Entfernung $\lambda$ von der Ebene und trägt den
Wert von $Q$ von dort mit.
```
Reason: "von … von … mit, in der Entfernung …": the place trails after the verb particle as an English apposition.

**F17** · Where: ch12_01.tex:165–166 · Severity: suggestion · Pattern: B
Now:
```tex
den Gradienten mal die Strecke (eine lineare Näherung),
$Q(\pm\lambda)=Q(0)\pm\lambda\,\mathrm{d}Q/\mathrm{d}z$.
```
Proposed:
```tex
den Gradienten mal die Strecke. In linearer Näherung ist
$Q(\pm\lambda)=Q(0)\pm\lambda\,\mathrm{d}Q/\mathrm{d}z$.
```
Reason: the formula trails after a parenthesis; as its own statement it reads as the result it is.

**F18** · Where: ch12_01.tex:235–236 · Severity: suggestion · Pattern: C
Now:
```tex
Wir nehmen die Stoßdurchmesser, die
Abschnitt~\ref{sec-ch11-collisions} mit einem vollständigeren Modell der Kräfte erhalten hat.
```
Proposed:
```tex
Wir verwenden die Stoßdurchmesser aus
Abschnitt~\ref{sec-ch11-collisions}, die dort mit einem vollständigeren Modell der Kräfte bestimmt wurden.
```
Reason: object relative with a section as subject ("die Abschnitt … erhalten hat") makes the reader parse twice; "nehmen" renders "take".

**F19** · Where: ch12_01.tex:239–240 · Severity: suggestion · Pattern: A
Now:
```tex
\val{s121-he-fs}, während die kleinere Wärmekapazität einen Faktor \val{s121-he-fc} kostet.
Zusammen sagen sie voraus,
```
Proposed:
```tex
\val{s121-he-fs}. Die kleinere Wärmekapazität kostet dagegen einen Faktor \val{s121-he-fc}.
Zusammen sagen die drei Faktoren voraus,
```
Reason: three factors in one ", und …, während" sentence; the next "sie" then has no clear antecedent.

**F20** · Where: ch12_01.tex:258–261 · Severity: should-fix · Pattern: B
Now:
```tex
Argonatome tragen nur Translationsenergie, mit $C_{V,\mathrm{m}}=\frac{3}{2}R$
${}=\SI{\val{s121-cv-mono}}{\joule\per\kelvin\per\mole}$, gegenüber
\SI{\val{s121-cv-n2}}{\joule\per\kelvin\per\mole} für Stickstoff, dessen Moleküle auch rotieren
(Abschnitt~\ref{sec-ch02-heatcap}).
```
Proposed:
```tex
Für Argonatome, die nur Translationsenergie tragen, ist $C_{V,\mathrm{m}}=\frac{3}{2}R$
${}=\SI{\val{s121-cv-mono}}{\joule\per\kelvin\per\mole}$; für Stickstoff, dessen Moleküle auch rotieren,
sind es \SI{\val{s121-cv-n2}}{\joule\per\kelvin\per\mole}
(Abschnitt~\ref{sec-ch02-heatcap}).
```
Reason: both values trail after the verb as "mit …, gegenüber …" (English "with …, against …").

**F21** · Where: ch12_01.tex:261–262 · Severity: suggestion · Pattern: E
Now:
```tex
sodass die mittlere
Geschwindigkeit von Stickstoff \val{s121-ip-vratio}-mal so groß ist wie ihre.
```
Proposed:
```tex
sodass sich
Stickstoffmoleküle im Mittel \val{s121-ip-vratio}-mal so schnell bewegen wie Argonatome.
```
Reason: the clause ends on "wie ihre", which sends the reader back two clauses for the referent.

**F22** · Where: ch12_01.tex:263–264 · Severity: should-fix · Pattern: B
Now:
```tex
Durchmesser von Argon wirkt in die andere Richtung, um den Faktor \val{s121-ip-sratio} im
Stoßquerschnitt.
```
Proposed:
```tex
Durchmesser von Argon wirkt in die andere Richtung: Er verkleinert den Stoßquerschnitt um den
Faktor \val{s121-ip-sratio}.
```
Reason: "um den Faktor … im Stoßquerschnitt" trails after the verb with no verb of its own.

**F23** · Where: ch12_01.tex:265 · Severity: should-fix · Pattern: C
Now:
```tex
Spalt, die die Abschätzung nicht berücksichtigt.
```
Proposed:
```tex
Spalt; beides berücksichtigt die Abschätzung nicht.
```
Reason: "die die Abschätzung nicht berücksichtigt" can be read with the relative pronoun as subject (convection not considering the estimate).

**F24** · Where: ch12_01.tex:270–274 · Severity: should-fix · Pattern: G
Now:
```tex
Gesucht ist eine Abschätzung des Selbstdiffusionskoeffizienten von Stickstoff bei
\SI{\val{s121-we-T}}{\kelvin} und \SI{\val{s121-we-p}}{\bar} nach Gl.~\ref{eq-ch12-flx-d}, mit dem
Moleküldurchmesser $d=\SI{\val{s121-we-d-nm}}{\nano\metre}$, und ihr Vergleich mit dem Messwert,
$\val{s121-we-Datm-m}\times10^{\val{s121-we-Datm-e}}\ \mathrm{m^2\,s^{-1}}$ bei
\val{s121-atm}~atm.
```
Proposed:
```tex
Gesucht ist der Selbstdiffusionskoeffizient von Stickstoff bei
\SI{\val{s121-we-T}}{\kelvin} und \SI{\val{s121-we-p}}{\bar}, abgeschätzt nach Gl.~\ref{eq-ch12-flx-d} mit dem
Moleküldurchmesser $d=\SI{\val{s121-we-d-nm}}{\nano\metre}$. Die Abschätzung ist mit dem Messwert
$\val{s121-we-Datm-m}\times10^{\val{s121-we-Datm-e}}\ \mathrm{m^2\,s^{-1}}$ bei
\val{s121-atm}~atm zu vergleichen.
```
Reason: "eine Abschätzung … und ihr Vergleich" is nominal style; the value after "Messwert," is a trailing apposition.

**F25** · Where: ch12_01.tex:298 · Severity: should-fix · Pattern: A
Now:
```tex
denn ein Pascal mal ein Quadratmeter ist ein Newton, und die mittlere freie Weglänge ist
```
Proposed:
```tex
denn ein Pascal mal ein Quadratmeter ist ein Newton. Die mittlere freie Weglänge ist
```
Reason: ", und" after "denn" makes the mean free path look like part of the reason.

**F26** · Where: ch12_01.tex:315–316 · Severity: suggestion · Pattern: B
Now:
```tex
\step{Jetzt Sie} Schätzen Sie den Selbstdiffusionskoeffizienten von Argon unter denselben
Bedingungen ab, mit $d=\SI{\val{s121-yt-d-nm}}{\nano\metre}$, und vergleichen Sie ihn mit dem
```
Proposed:
```tex
\step{Jetzt Sie} Schätzen Sie mit $d=\SI{\val{s121-yt-d-nm}}{\nano\metre}$ den Selbstdiffusionskoeffizienten
von Argon unter denselben Bedingungen ab, und vergleichen Sie ihn mit dem
```
Reason: the diameter trails after the particle "ab" (§3c).

**F27** · Where: ch12_01.tex:377–378 · Severity: should-fix · Pattern: E
Now:
```tex
Moleküldurchmesser; die Moleküle sind also nicht mehr klein gegen die Strecke, die sie zwischen zwei
Stößen zurücklegen, wie die Herleitung annahm.
```
Proposed:
```tex
Moleküldurchmesser. Die Herleitung nahm an, dass die Moleküle klein gegen die Strecke zwischen zwei
Stößen sind; das trifft hier nicht mehr zu.
```
Reason: "nicht mehr klein …, wie die Herleitung annahm" reads as if the derivation had assumed they are not small.

**F28** · Where: ch12_01.tex:397 · Severity: suggestion · Pattern: B
Now:
```tex
Viskositäten wie eine Potenz von $T$, mit dem Exponenten \val{s121-exp-n2} bei Stickstoff,
```
Proposed:
```tex
Viskositäten wie eine Potenz von $T$. Der Exponent beträgt \val{s121-exp-n2} bei Stickstoff,
```
Reason: three values hang after the verb in a "mit dem Exponenten" tail; the continuation "…; das sind die Steigungen" stays as it is.

**F29** · Where: ch12_01.tex:417–418 · Severity: suggestion · Pattern: B
Now:
```tex
  $\frac{1}{2}$, die $\eta\propto T^{1/2}$ entspricht, der Vorhersage von Gl.~\ref{eq-ch12-flx-eta}
  für harte Kugeln.}
```
Proposed:
```tex
  $\frac{1}{2}$; sie entspricht der Vorhersage $\eta\propto T^{1/2}$ von Gl.~\ref{eq-ch12-flx-eta}
  für harte Kugeln.}
```
Reason: dative apposition after the verb ("entspricht, der Vorhersage …"); the formula belongs to "Vorhersage".

**F30** · Where: ch12_01.tex:480–482 · Severity: should-fix · Pattern: E
Now:
```tex
ergeben für das erste Verhältnis etwa
\val{s121-r1-about}, für Argon und Stickstoff (der Wert für Helium gilt für $\isotope{3}{He}$ in
$\isotope{4}{He}$), und für das zweite etwa \val{s121-r2-about}.
```
Proposed:
```tex
ergeben für das erste Verhältnis bei
Argon und Stickstoff etwa \val{s121-r1-about} (der Wert für Helium gilt für $\isotope{3}{He}$ in
$\isotope{4}{He}$) und für das zweite etwa \val{s121-r2-about}.
```
Reason: "für Argon und Stickstoff" after the value reads as a second, parallel "für" phrase; the gases belong before the value.

### ch12_01_practice.tex

**F31** · Where: ch12_01_practice.tex:30–31 · Severity: suggestion · Pattern: E
Now:
```tex
(a) bei \SI{\val{s121-p0}}{\bar} und (b) bei \SI{\val{s121-p2-p}}{\bar}, beide Male bei
\SI{\val{s121-tab-T}}{\kelvin}, wie in einer Hochdruckzelle.}
```
Proposed:
```tex
(a) bei \SI{\val{s121-p0}}{\bar} und (b) bei \SI{\val{s121-p2-p}}{\bar} wie in einer Hochdruckzelle,
beide Male bei \SI{\val{s121-tab-T}}{\kelvin}.}
```
Reason: at the end "wie in einer Hochdruckzelle" attaches to both parts; it belongs to (b), the high pressure.

**F32** · Where: ch12_01_practice.tex:50–52 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s121-tab-T}}{\kelvin} und \SI{\val{s121-we-p}}{\bar} mit Gl.~\ref{eq-ch12-flx-kappa} ab,
mit einem Durchmesser von \SI{\val{s121-p4-d-nm}}{\nano\metre} und $C_{V,\mathrm{m}}=\frac{3}{2}R$,
und drücken Sie sie
```
Proposed:
```tex
\SI{\val{s121-tab-T}}{\kelvin} und \SI{\val{s121-we-p}}{\bar} mit Gl.~\ref{eq-ch12-flx-kappa},
einem Durchmesser von \SI{\val{s121-p4-d-nm}}{\nano\metre} und $C_{V,\mathrm{m}}=\frac{3}{2}R$ ab,
und drücken Sie sie
```
Reason: the inputs trail after the particle "ab" in a second "mit" phrase.

**F33** · Where: ch12_01_practice.tex:55–59 · Severity: should-fix · Pattern: E
Now:
```tex
Berechnen Sie mit den Wärmeleitfähigkeiten bei
\SI{\val{s121-T0}}{\kelvin}, nämlich \SI{\val{s121-kap-he}}{\watt\per\metre\per\kelvin} für Helium und
\SI{\val{s121-kap-ar}}{\watt\per\metre\per\kelvin} für Argon, die Energie, die pro Flächen- und
Zeiteinheit durch Wärmeleitung als Wärme über eine Schicht jedes der beiden Gase übertragen wird,
sowie das Verhältnis der beiden Werte.}
```
Proposed:
```tex
Berechnen Sie für jedes der beiden Gase die Energie, die pro Flächen- und Zeiteinheit durch
Wärmeleitung als Wärme über die Schicht übertragen wird, sowie das Verhältnis der beiden Werte.
Verwenden Sie die Wärmeleitfähigkeiten bei \SI{\val{s121-T0}}{\kelvin}:
\SI{\val{s121-kap-he}}{\watt\per\metre\per\kelvin} für Helium und
\SI{\val{s121-kap-ar}}{\watt\per\metre\per\kelvin} für Argon.}
```
Reason: the object of "Berechnen Sie" comes only after 20 words of data; the task first, the data second.

**F34** · Where: ch12_01_practice.tex:61–62 · Severity: suggestion · Pattern: C
Now:
```tex
aus den NIST-Gleichungen, die
Abbildung~\ref{fig-ch12-flx-temp} zugrunde liegen,
```
Proposed:
```tex
aus den NIST-Gleichungen, auf denen
Abbildung~\ref{fig-ch12-flx-temp} beruht,
```
Reason: "die Abbildung" first reads as article and noun ("the figure"), a garden path.

**F35** · Where: ch12_01_practice.tex:66–67 · Severity: should-fix · Pattern: B
Now:
```tex
(Abschnitt~\ref{sec-ch02-heatcap}), ein Wert, der sich bis \SI{\val{s121-tab-T}}{\kelvin} wenig
ändert.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch02-heatcap}); dieser Wert ändert sich bis \SI{\val{s121-tab-T}}{\kelvin}
wenig.
```
Reason: ", ein Wert, der …" is the trailing apposition the role file names.

**F36** · Where: ch12_01_practice.tex:76–77 · Severity: should-fix · Pattern: B
Now:
```tex
Stoßdurchmesser aus der gemessenen Viskosität mit dem Ergebnis einer vollständigen Theorie harter
Kugeln gewonnen, $\eta=\frac{5}{16}(\pi mk_\mathrm{B}T)^{1/2}/(\pi d^2)$.
```
Proposed:
```tex
Stoßdurchmesser aus der gemessenen Viskosität gewonnen, und zwar mit dem Ergebnis
$\eta=\frac{5}{16}(\pi mk_\mathrm{B}T)^{1/2}/(\pi d^2)$ einer vollständigen Theorie harter Kugeln.
```
Reason: the formula that names "Ergebnis" stands after the verb (§3c, OS's P4).

**F37** · Where: ch12_01_practice.tex:86–87 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Bei welchem Druck ist die mittlere freie Weglänge, mit dem Durchmesser aus
Beispiel~\ref{ex-ch12-flx-n2}, gleich der Spaltbreite?
```
Proposed:
```tex
(a) Bei welchem Druck ist die mittlere freie Weglänge gleich der Spaltbreite? Verwenden Sie den
Durchmesser aus Beispiel~\ref{ex-ch12-flx-n2}.
```
Reason: the inserted "mit dem Durchmesser …" splits the question; the instruction reads better on its own.

### ch12_01_solutions.tex

**F38** · Where: ch12_01_solutions.tex:5 · Severity: suggestion · Pattern: B
Now:
```tex
Geschwindigkeit wächst, wie $T^{1/2}$, und $D$ und $\eta$ folgen ihr.
```
Proposed:
```tex
Geschwindigkeit wächst proportional zu $T^{1/2}$, und $D$ und $\eta$ folgen ihr.
```
Reason: ", wie $T^{1/2}$," between commas reads as "as (does)" rather than "in proportion to".

**F39** · Where: ch12_01_solutions.tex:48–49 · Severity: suggestion · Pattern: B
Now:
```tex
proportional zum Druck, um den Faktor \val{s121-p-hi}, und die mittlere freie Weglänge,
$\lambda=k_\mathrm{B}T/(\sqrt{2}\,\sigma p)$, schrumpft um denselben Faktor.
```
Proposed:
```tex
proportional zum Druck, also um den Faktor \val{s121-p-hi}, und die mittlere freie Weglänge
$\lambda=k_\mathrm{B}T/(\sqrt{2}\,\sigma p)$ schrumpft um denselben Faktor.
```
Reason: two comma-bound appositions in one clause; the formula can stand directly after its noun without commas.

**F40** · Where: ch12_01_solutions.tex:72–74 · Severity: suggestion · Pattern: E
Now:
```tex
Gl.~\ref{eq-ch01-spd-mfp} ergibt $\lambda=k_\mathrm{B}T/(\sqrt{2}\,\sigma p)$
${}=\val{s121-p4-lam-m}\times10^{\val{s121-p4-lam-e}}\ \mathrm{m}$
mit $k_\mathrm{B}T=\val{s121-we-kt-m}\times10^{\val{s121-we-kt-e}}\ \mathrm{J}$.
```
Proposed:
```tex
mit $k_\mathrm{B}T=\val{s121-we-kt-m}\times10^{\val{s121-we-kt-e}}\ \mathrm{J}$ ergibt
Gl.~\ref{eq-ch01-spd-mfp} den Wert $\lambda=k_\mathrm{B}T/(\sqrt{2}\,\sigma p)$
${}=\val{s121-p4-lam-m}\times10^{\val{s121-p4-lam-e}}\ \mathrm{m}$.
```
Reason: an input trails after the result; known first, result last.

**F41** · Where: ch12_01_solutions.tex:137–138 · Severity: suggestion · Pattern: A
Now:
```tex
${}=2\sqrt{2}\,(mk_\mathrm{B}T/\pi)^{1/2}$, und das
$\sqrt{2}$ kürzt sich weg; es bleibt
```
Proposed:
```tex
${}=2\sqrt{2}\,(mk_\mathrm{B}T/\pi)^{1/2}$. Das
$\sqrt{2}$ kürzt sich weg, und es bleibt
```
Reason: "so …, also …, und …; es bleibt" chains four steps in one sentence.

**F42** · Where: ch12_01_solutions.tex:145 · Severity: suggestion · Pattern: B
Now:
```tex
derselbe Bruchteil für jedes Gas (die gerundeten
```
Proposed:
```tex
und das ist derselbe Bruchteil für jedes Gas (die gerundeten
```
Reason: a bare apposition after a displayed equation has nothing to attach to (OS's P3, ", die Rydberg-Konstante").

**F43** · Where: ch12_01_solutions.tex:149 · Severity: should-fix · Pattern: C
Now:
```tex
braucht eine Größe, die die Anpassung nicht festgelegt hat,
```
Proposed:
```tex
braucht eine Größe, die nicht durch die Anpassung festgelegt ist,
```
Reason: "die die Anpassung … festgelegt hat" can be read with "die" as subject (a quantity that fixed the fit).

**F44** · Where: ch12_01_solutions.tex:159–161 · Severity: should-fix · Pattern: B
Now:
```tex
Jedes trägt Impuls über den ganzen Spalt, eine Strecke, die durch die Platten
festgelegt ist und nicht durch $\lambda$, während die Zahl der Moleküle, die ihn pro Sekunde
durchqueren, weiterhin proportional zum Druck fällt.
```
Proposed:
```tex
Jedes trägt Impuls über den ganzen Spalt, also über eine Strecke, die durch die Platten
festgelegt ist und nicht durch $\lambda$. Die Zahl der Moleküle, die den Spalt pro Sekunde
durchqueren, fällt dagegen weiterhin proportional zum Druck.
```
Reason: trailing ", eine Strecke, die …" plus "ihn", which can mean the gap or the momentum.

**F45** · Where: ch12_01_solutions.tex:163 · Severity: suggestion · Pattern: C
Now:
```tex
die Viskosität, die sie liefert, sagt die Reibung daher
```
Proposed:
```tex
die Viskosität aus dieser Gleichung sagt die Reibung daher
```
Reason: "die …, die sie liefert": both pronouns are feminine and either can be subject.

### ch12_02.tex

**F46** · Where: ch12_02.tex:9 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s122-lead-rms}}{\micro\metre} aus, gemessen als quadratisch gemittelte Strecke, die ihre
```
Proposed:
```tex
\SI{\val{s122-lead-rms}}{\micro\metre} aus; gemeint ist die quadratisch gemittelte Strecke, die ihre
```
Reason: the participle tail "gemessen als …" after the verb is an English trailing modifier.

**F47** · Where: ch12_02.tex:15 · Severity: should-fix · Pattern: A
Now:
```tex
ändert, und sie lässt sich einfach als Irrfahrt einzelner Moleküle deuten.
```
Proposed:
```tex
ändert. Zudem lässt sie sich einfach als Irrfahrt einzelner Moleküle deuten.
```
Reason: after "sobald wir fragen, wie …", ", und sie" is first read as part of the "wie" clause.

**F48** · Where: ch12_02.tex:15–16 · Severity: suggestion · Pattern: E
Now:
```tex
In einer Flüssigkeit legt
die Viskosität den Diffusionskoeffizienten eines gelösten Stoffs fest und mit ihm die größte
```
Proposed:
```tex
In einer Flüssigkeit bestimmt
die Viskosität den Diffusionskoeffizienten eines gelösten Stoffs und mit ihm die größte
```
Reason: the second object hangs after the closed bracket "legt … fest"; "bestimmt" has no bracket.

**F49** · Where: ch12_02.tex:35–36 · Severity: suggestion · Pattern: A
Now:
```tex
hier hängt $c_\mathrm{B}$ nur von $x$ und $t$ ab, die
festgehaltene Variable ist also jeweils die andere, und wir lassen den Index weg.
```
Proposed:
```tex
hier hängt $c_\mathrm{B}$ nur von $x$ und $t$ ab. Die
festgehaltene Variable ist also jeweils die andere, und wir lassen den Index weg.
```
Reason: three main clauses after a semicolon, joined by comma and ", und".

**F50** · Where: ch12_02.tex:60–61 · Severity: suggestion · Pattern: B
Now:
```tex
wie sich die Steigung des Profils entlang $x$ ändert, und damit, wie sich die Kurve biegt, ihre
Krümmung.
```
Proposed:
```tex
wie sich die Steigung des Profils entlang $x$ ändert, und damit die Krümmung, also wie sich die
Kurve biegt.
```
Reason: the defined word arrives last as a trailing apposition (", ihre Krümmung").

**F51** · Where: ch12_02.tex:63–64 · Severity: suggestion · Pattern: C
Now:
```tex
Das sind die Vorzeichen an einem Minimum und einem Maximum, die
Abschnitt~\ref{sec-ch01-vdw} für die Van-der-Waals-Isotherme verwendet hat.
```
Proposed:
```tex
Diese Vorzeichen an einem Minimum und einem Maximum hat
Abschnitt~\ref{sec-ch01-vdw} für die Van-der-Waals-Isotherme verwendet.
```
Reason: "die" can point to the signs or to "Minimum und Maximum".

**F52** · Where: ch12_02.tex:69 · Severity: should-fix · Pattern: A
Now:
```tex
wo die Krümmung negativ ist, und eine Senke füllt sich.
```
Proposed:
```tex
wo die Krümmung negativ ist; eine Senke dagegen füllt sich.
```
Reason: ", und eine Senke füllt sich" is first read as part of the "weil … wo" clause.

**F53** · Where: ch12_02.tex:69–70 · Severity: suggestion · Pattern: C
Now:
```tex
Ein gerades Profil, entlang dessen das erste
Ficksche Gesetz überall dieselbe Stromdichte ergibt, transportiert B gleichmäßig
```
Proposed:
```tex
Entlang eines geraden Profils ergibt das erste
Ficksche Gesetz überall dieselbe Stromdichte. Ein solches Profil transportiert B gleichmäßig
```
Reason: the subject carries a relative clause, and the sentence then runs on through "ohne …, denn …".

**F54** · Where: ch12_02.tex:72–74 · Severity: should-fix · Pattern: C
Now:
```tex
der einzige Fall, den das erste Ficksche Gesetz vollständig beschreibt; ein
Konzentrationsunterschied, der sich mit der Zeit ausgleicht, wie im Rohr mit markiertem Gas aus
Abschnitt~\ref{sec-ch12-gases}, braucht Gl.~\ref{eq-ch12-dif-fick2}.
```
Proposed:
```tex
der einzige Fall, den das erste Ficksche Gesetz vollständig beschreibt. Gleicht sich
ein Konzentrationsunterschied mit der Zeit aus, wie im Rohr mit markiertem Gas aus
Abschnitt~\ref{sec-ch12-gases}, so braucht man Gl.~\ref{eq-ch12-dif-fick2}.
```
Reason: relative clause and "wie" insertion keep the verb back for 17 words, and a difference "needing" an equation is English.

**F55** · Where: ch12_02.tex:84–85 · Severity: should-fix · Pattern: E
Now:
```tex
Wir nehmen Diffusion allein entlang $x$ an, einen Diffusionskoeffizienten $D$, der nicht von
Konzentration oder Ort abhängt, und keine Reaktion, die B bildet oder verbraucht.
```
Proposed:
```tex
Wir nehmen an, dass B allein entlang $x$ diffundiert, dass der Diffusionskoeffizient $D$ nicht von
Konzentration oder Ort abhängt und dass keine Reaktion B bildet oder verbraucht.
```
Reason: two of the three objects stand after the closed bracket "nehmen … an".

**F56** · Where: ch12_02.tex:103–105 · Severity: suggestion · Pattern: E
Now:
```tex
so wird der Quotient rechts zur Ableitung
$\partial J_\mathrm{B}/\partial x$, nach der Definition der Ableitung als Grenzwert eines
Differenzenquotienten, und die
```
Proposed:
```tex
so wird der Quotient rechts nach der Definition der Ableitung als
Grenzwert eines Differenzenquotienten zur Ableitung $\partial J_\mathrm{B}/\partial x$, und die
```
Reason: the justification trails after the result as an inserted phrase.

**F57** · Where: ch12_02.tex:111 · Severity: suggestion · Pattern: B
Now:
```tex
das erste Ficksche Gesetz ein, $J_\mathrm{B}=-D\,\partial c_\mathrm{B}/\partial x$, und ziehen die
```
Proposed:
```tex
das erste Ficksche Gesetz $J_\mathrm{B}=-D\,\partial c_\mathrm{B}/\partial x$ ein und ziehen die
```
Reason: the formula that names the law stands after the particle "ein" (§3c).

**F58** · Where: ch12_02.tex:125–127 · Severity: should-fix · Pattern: C
Now:
```tex
Zur Zeit $t=0$ werde eine dünne Schicht B in der Ebene $x=0$ einer Säule ruhender Flüssigkeit
aufgebracht, die so lang ist, dass ihre Enden keine Rolle spielen, zum Beispiel etwas gelöster
Sauerstoff, der über den ganzen Querschnitt eines Rohrs mit Wasser freigesetzt wird.
```
Proposed:
```tex
Zur Zeit $t=0$ werde in der Ebene $x=0$ einer Säule ruhender Flüssigkeit eine dünne Schicht B
aufgebracht, zum Beispiel etwas gelöster Sauerstoff, der über den ganzen Querschnitt eines Rohrs mit
Wasser freigesetzt wird. Die Säule sei so lang, dass ihre Enden keine Rolle spielen.
```
Reason: "die so lang ist" can point to Schicht, Säule or Flüssigkeit, and the example then trails far from "Schicht B".

**F59** · Where: ch12_02.tex:127–129 · Severity: should-fix · Pattern: B
Now:
```tex
Die Moleküle breiten sich nach
beiden Seiten aus, und die Lösung des zweiten Fickschen Gesetzes für diese Anfangsbedingung, bezogen auf
ihren eigenen Wert in der Mitte, lautet
```
Proposed:
```tex
Die Moleküle breiten sich nach
beiden Seiten aus. Bezieht man die Konzentration auf ihren eigenen Wert in der Mitte, so lautet die
Lösung des zweiten Fickschen Gesetzes für diese Anfangsbedingung
```
Reason: "bezogen auf ihren eigenen Wert" seems to refer to the solution or the initial condition, not the concentration.

**F60** · Where: ch12_02.tex:147–152 · Severity: should-fix · Pattern: B
Now:
```tex
Die Breite des sich ausbreitenden Profils ist demnach
\[
  x_\mathrm{rms}=(2Dt)^{1/2},
\]
die quadratisch gemittelte Verschiebung der Moleküle entlang $x$, und sie wächst mit der
Quadratwurzel der Zeit.
```
Proposed:
```tex
Die Breite des sich ausbreitenden Profils, die quadratisch gemittelte Verschiebung der Moleküle
entlang $x$, ist demnach
\[
  x_\mathrm{rms}=(2Dt)^{1/2},
\]
und sie wächst mit der Quadratwurzel der Zeit.
```
Reason: the apposition after the displayed equation is OS's P3 pattern; it identifies "Breite" and goes next to it.

**F61** · Where: ch12_02.tex:206–208 · Severity: should-fix · Pattern: A
Now:
```tex
Wahrscheinlichkeit $+l^2$ oder $-l^2$, also mitteln sich die gemischten Terme zu null, und die
\term{mittlere quadratische Verschiebung} (engl. \engl{\textit{mean square displacement}}), mit spitzen
Klammern für den Mittelwert über viele Moleküle geschrieben, ist
```
Proposed:
```tex
Wahrscheinlichkeit $+l^2$ oder $-l^2$, also mitteln sich die gemischten Terme zu null. Schreiben wir
den Mittelwert über viele Moleküle mit spitzen Klammern, so ist die
\term{mittlere quadratische Verschiebung} (engl. \engl{\textit{mean square displacement}})
```
Reason: a definition in a ", also …, und" chain, with a participle insertion before the verb.

**F62** · Where: ch12_02.tex:221 · Severity: suggestion · Pattern: B
Now:
```tex
Breite der Gauß-Funktion überein, $x_\mathrm{rms}^2=2Dt$.
```
Proposed:
```tex
Breite der Gauß-Funktion ($x_\mathrm{rms}^2=2Dt$) überein.
```
Reason: the formula trails after the particle "überein" (§3c).

**F63** · Where: ch12_02.tex:250 · Severity: suggestion · Pattern: B
Now:
```tex
sondern mit der Quadratwurzel der Zeit, Gl.~\ref{eq-ch12-dif-msd}.
```
Proposed:
```tex
sondern mit der Quadratwurzel der Zeit (Gl.~\ref{eq-ch12-dif-msd}).
```
Reason: a bare equation reference as trailing apposition; German puts references in parentheses.

**F64** · Where: ch12_02.tex:257 · Severity: suggestion · Pattern: B
Now:
```tex
zurück, rund das $10^{\val{s122-o2-path-e}}$-Fache der Strecke, um die es tatsächlich vorankommt.
```
Proposed:
```tex
zurück. Das ist rund das $10^{\val{s122-o2-path-e}}$-Fache der Strecke, um die es tatsächlich vorankommt.
```
Reason: trailing apposition after the particle "zurück".

**F65** · Where: ch12_02.tex:264 · Severity: should-fix · Pattern: B
Now:
```tex
Zwischenraum aus, den synaptischen Spalt, und die Moleküle diffundieren zu Rezeptoren in der Membran
```
Proposed:
```tex
Zwischenraum, den synaptischen Spalt, aus. Die Moleküle diffundieren zu Rezeptoren in der Membran
```
Reason: the apposition stands after the particle "aus", far from "Zwischenraum", and a ", und" clause follows.

**F66** · Where: ch12_02.tex:269 · Severity: suggestion · Pattern: G
Now:
```tex
Mitte des gemessenen Bereichs) zu durchqueren, sowie der Zeiten für die beiden Enden des Bereichs.
```
Proposed:
```tex
Mitte des gemessenen Bereichs) zu durchqueren. Abzuschätzen sind auch die Zeiten für die beiden Enden des Bereichs.
```
Reason: the genitive "sowie der Zeiten" refers back across a whole infinitive clause to "Abschätzung".

**F67** · Where: ch12_02.tex:321 · Severity: suggestion · Pattern: A
Now:
```tex
Stöße der Wärmebewegung aus, und der Diffusionskoeffizient ist diese Beweglichkeit, multipliziert
```
Proposed:
```tex
Stöße der Wärmebewegung aus. Der Diffusionskoeffizient ist diese Beweglichkeit, multipliziert
```
Reason: the conclusion of the paragraph deserves its own sentence rather than a ", und" tail.

**F68** · Where: ch12_02.tex:327–328 · Severity: suggestion · Pattern: E
Now:
```tex
Sie besagt, dass ein Molekül in einer wärmeren oder weniger viskosen
Flüssigkeit schneller diffundiert und langsamer, wenn es größer ist.
```
Proposed:
```tex
Sie besagt, dass ein Molekül schneller diffundiert, wenn die Flüssigkeit wärmer oder weniger
viskos ist, und langsamer, wenn es größer ist.
```
Reason: "und langsamer, wenn …" after the verb has no parallel first half; the two conditions now match.

**F69** · Where: ch12_02.tex:339 · Severity: suggestion · Pattern: B
Now:
```tex
von \SI{\val{s122-se-vmol}}{\nano\metre\cubed}, das Volumen einer Kugel mit dem Radius
```
Proposed:
```tex
von \SI{\val{s122-se-vmol}}{\nano\metre\cubed}. Das ist das Volumen einer Kugel mit dem Radius
```
Reason: trailing apposition after a value, with a second formula at its end.

**F70** · Where: ch12_02.tex:346–347 · Severity: suggestion · Pattern: C
Now:
```tex
Die Form mit Gleitbedingung passt also besser zu Wasser als die Form mit Haftbedingung, die
eine Kugel voraussetzt, die viel größer ist als ihre Nachbarn.
```
Proposed:
```tex
Zu Wasser passt also die Form mit Gleitbedingung besser; die Form mit Haftbedingung setzt
eine Kugel voraus, die viel größer ist als ihre Nachbarn.
```
Reason: "die eine Kugel voraussetzt, die …": nested relatives, and the first "die" can be read as object.

**F71** · Where: ch12_02.tex:366–370 · Severity: suggestion · Pattern: A
Now:
```tex
\val{s122-se-Tr}, das Verhältnis der
Viskositäten, linear in $\ln\eta$ aus den tabellierten Werten interpoliert, den Faktor
\val{s122-se-er}. Zusammen ergeben sie den vorhergesagten Faktor \val{s122-se-pred}, in guter
Übereinstimmung mit dem gemessenen Faktor \val{s122-se-meas}, und fast der gesamte Anstieg kommt von
der Viskosität.
```
Proposed:
```tex
\val{s122-se-Tr}. Das Verhältnis der
Viskositäten, linear in $\ln\eta$ aus den tabellierten Werten interpoliert, liefert den Faktor
\val{s122-se-er}. Zusammen ergeben beide den vorhergesagten Faktor \val{s122-se-pred}, in guter
Übereinstimmung mit dem gemessenen Faktor \val{s122-se-meas}. Fast der gesamte Anstieg kommt von
der Viskosität.
```
Reason: gapping across a participle insertion (verb "liefert" left out), then a ", und" tail with a new finding.

**F72** · Where: ch12_02.tex:375–376 · Severity: suggestion · Pattern: A
Now:
```tex
Partner zueinander diffundieren (Abschnitt~\ref{sec-ch11-collisions}), und mit den Fickschen
Gesetzen lässt sich diese Grenze berechnen.
```
Proposed:
```tex
Partner zueinander diffundieren (Abschnitt~\ref{sec-ch11-collisions}). Mit den Fickschen
Gesetzen lässt sich diese Grenze berechnen.
```
Reason: the program of the subsection is a separate statement, not a ", und" tail.

**F73** · Where: ch12_02.tex:377 · Severity: suggestion · Pattern: C
Now:
```tex
A reagiert, das es berührt.
```
Proposed:
```tex
A reagiert, sobald sich die beiden berühren.
```
Reason: "das …, das es berührt": nested neuter relatives, and "das es" can be read either way round.

**F74** · Where: ch12_02.tex:382–383 · Severity: suggestion · Pattern: B
Now:
```tex
Kontaktkugel den Ausdruck $4\pi d_\mathrm{AB}D_\mathrm{AB}[\mathrm{A}]$, eine Stoffmenge an A pro
Zeiteinheit.
```
Proposed:
```tex
Kontaktkugel, eine Stoffmenge an A pro Zeiteinheit, den Ausdruck
$4\pi d_\mathrm{AB}D_\mathrm{AB}[\mathrm{A}]$.
```
Reason: the apposition names "Strom" but trails after the formula.

**F75** · Where: ch12_02.tex:406–408 · Severity: should-fix · Pattern: B
Now:
```tex
$N_\mathrm{A}[\mathrm{B}]$, so erhalten wir die Geschwindigkeit der Zusammentreffen,
$4\pi d_\mathrm{AB}D_\mathrm{AB}N_\mathrm{A}[\mathrm{A}][\mathrm{B}]$, eine Stoffmenge pro Volumen-
und Zeiteinheit.
```
Proposed:
```tex
$N_\mathrm{A}[\mathrm{B}]$, so ist die Geschwindigkeit der Zusammentreffen, eine Stoffmenge pro Volumen-
und Zeiteinheit, gleich $4\pi d_\mathrm{AB}D_\mathrm{AB}N_\mathrm{A}[\mathrm{A}][\mathrm{B}]$.
```
Reason: two trailing appositions in a row (formula, then unit description); the formula is the result and goes last.

**F76** · Where: ch12_02.tex:417–418 · Severity: should-fix · Pattern: C
Now:
```tex
das ist der Fall, den Abschnitt~\ref{sec-ch11-collisions}
Diffusionskontrolle genannt hat.
```
Proposed:
```tex
das ist der Fall, der in Abschnitt~\ref{sec-ch11-collisions}
Diffusionskontrolle hieß.
```
Reason: "den Abschnitt" reads as article and noun ("the section", accusative), a garden path.

**F77** · Where: ch12_02.tex:423 · Severity: suggestion · Pattern: A
Now:
```tex
${}=k_\mathrm{B}T/(3\pi\eta r_\mathrm{A})$ ist, und der Kontaktabstand ist
```
Proposed:
```tex
${}=k_\mathrm{B}T/(3\pi\eta r_\mathrm{A})$ ist. Der Kontaktabstand ist
```
Reason: ", und" after a "sodass" clause first reads as still inside it.

**F78** · Where: ch12_02.tex:432–433 · Severity: suggestion · Pattern: A
Now:
```tex
bietet aber ein größeres Ziel, und die
beiden Effekte heben sich genau auf,
```
Proposed:
```tex
bietet aber ein größeres Ziel. Die
beiden Effekte heben sich genau auf,
```
Reason: three clauses and a "sodass" in one sentence; the cancellation is the point and gets its own sentence.

**F79** · Where: ch12_02.tex:445–446 · Severity: should-fix · Pattern: B
Now:
```tex
$k_\mathrm{d}=\val{s122-kd25-m}\times10^{\val{s122-kd25-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$, die in
Abschnitt~\ref{sec-ch11-collisions} genannte Obergrenze.
```
Proposed:
```tex
$k_\mathrm{d}=\val{s122-kd25-m}\times10^{\val{s122-kd25-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$. Das ist die in
Abschnitt~\ref{sec-ch11-collisions} genannte Obergrenze.
```
Reason: ", die in Abschnitt … genannte Obergrenze" after a value is OS's ", die Rydberg-Konstante" pattern.

**F80** · Where: ch12_02.tex:446–447 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Reaktion zwischen neutralen Molekülen
ähnlicher Größe, die überhaupt keine Barriere hat, ist dann nicht durch ihre Chemie begrenzt,
```
Proposed:
```tex
Hat eine Reaktion zwischen neutralen Molekülen
ähnlicher Größe überhaupt keine Barriere, so ist sie nicht durch ihre Chemie begrenzt,
```
Reason: "die überhaupt keine Barriere hat" first attaches to "Größe", the nearest feminine noun.

**F81** · Where: ch12_02.tex:454–456 · Severity: suggestion · Pattern: E
Now:
```tex
B-Molekül mit der Geschwindigkeitskonstante
$k_\mathrm{d}[\mathrm{A}]=\val{s122-kd-kA-m}\times10^{\val{s122-kd-kA-e}}\ \mathrm{s^{-1}}$ auf
A-Moleküle;
```
Proposed:
```tex
B-Molekül auf A-Moleküle, und zwar mit der Geschwindigkeitskonstante
$k_\mathrm{d}[\mathrm{A}]=\val{s122-kd-kA-m}\times10^{\val{s122-kd-kA-e}}\ \mathrm{s^{-1}}$;
```
Reason: the bracket "trifft … auf" spans a formula; the known event first, the new value last.

**F82** · Where: ch12_02.tex:463–466 · Severity: should-fix · Pattern: B
Now:
```tex
$\mathrm{H^+}+\mathrm{OH^-}\rightarrow\mathrm{H_2O}$, mit
$k=\val{s122-hoh-m}\times10^{\val{s122-hoh-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$ bei
\SI{\val{s122-c25}}{\degreeCelsius} (Abschnitt~\ref{sec-ch10-sequence}), verläuft
\val{s122-hoh-ratio}-mal so schnell, wie es $k_\mathrm{d}$ entspricht.
```
Proposed:
```tex
$\mathrm{H^+}+\mathrm{OH^-}\rightarrow\mathrm{H_2O}$ hat bei
\SI{\val{s122-c25}}{\degreeCelsius} die Geschwindigkeitskonstante
$k=\val{s122-hoh-m}\times10^{\val{s122-hoh-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$
(Abschnitt~\ref{sec-ch10-sequence}) und verläuft damit
\val{s122-hoh-ratio}-mal so schnell, wie es $k_\mathrm{d}$ entspricht.
```
Reason: a reaction equation, a value, a temperature and a reference stand between subject and verb.

**F83** · Where: ch12_02.tex:467–468 · Severity: should-fix · Pattern: A
Now:
```tex
Die entgegengesetzten Ladungen ziehen sich schon über den Kontaktabstand hinaus an, und die
beiden Ionen bewegen sich schneller
```
Proposed:
```tex
Erstens ziehen sich die entgegengesetzten Ladungen schon über den Kontaktabstand hinaus an.
Zweitens bewegen sich die beiden Ionen schneller
```
Reason: the text announces two parts and then joins them with ", und"; the second part also carries a "weil" clause.

**F84** · Where: ch12_02.tex:486–487 · Severity: should-fix · Pattern: C
Now:
```tex
(GFP), ein Protein von etwa \val{s122-gfp-kda}~kDa, das grün leuchtet und mit dem man andere
Proteine in lebenden Zellen markiert, diffundiert in Kochsalzlösung mit
```
Proposed:
```tex
(GFP) ist ein Protein von etwa \val{s122-gfp-kda}~kDa, das grün leuchtet; mit ihm markiert man andere
Proteine in lebenden Zellen. In Kochsalzlösung diffundiert es mit
```
Reason: apposition plus two relative clauses between subject and verb (about 20 words).

**F85** · Where: ch12_02.tex:492–494 · Severity: suggestion · Pattern: G
Now:
```tex
Für das Durchqueren einer Zelle von
\SI{\val{s122-cell-um}}{\micro\metre} Breite, eine
Größe, die wir als typisch wählen, braucht GFP
```
Proposed:
```tex
Um eine Zelle von
\SI{\val{s122-cell-um}}{\micro\metre} Breite zu durchqueren (eine
Größe, die wir als typisch wählen), braucht GFP
```
Reason: nominal "Für das Durchqueren" with an apposition before the verb; a verb and a parenthesis read faster.

**F86** · Where: ch12_02.tex:520–521 · Severity: suggestion · Pattern: E
Now:
```tex
Diese Zeiten liegen in Abbildung~\ref{fig-ch12-dif-times} auf einer gemeinsamen Skala, zusammen mit
dem Durchqueren des synaptischen Spalts.
```
Proposed:
```tex
Abbildung~\ref{fig-ch12-dif-times} zeigt diese Zeiten zusammen mit dem Durchqueren des synaptischen
Spalts auf einer gemeinsamen Skala.
```
Reason: "zusammen mit …" trails after the sentence is complete.

**F87** · Where: ch12_02.tex:524 · Severity: suggestion · Pattern: E
Now:
```tex
Über Millimeter kann sie das nicht,
```
Proposed:
```tex
Über Millimeter geht das nicht,
```
Reason: "sie" can be the cell or the diffusion; the impersonal form needs neither.

**F88** · Where: ch12_02.tex:538–539 · Severity: should-fix · Pattern: B
Now:
```tex
trägt das Blut den Sauerstoff durch Strömung, ein Transport, dessen Dauer nur proportional
zur Strecke wächst und nicht mit ihrem Quadrat.
```
Proposed:
```tex
trägt das Blut den Sauerstoff durch Strömung. Die Dauer dieses Transports wächst nur proportional
zur Strecke und nicht mit ihrem Quadrat.
```
Reason: ", ein Transport, dessen …" is the trailing apposition the role file names.

### ch12_02_practice.tex

**F89** · Where: ch12_02_practice.tex:6–7 · Severity: suggestion · Pattern: E
Now:
```tex
Geschwindigkeitskonstante steigen, fallen oder gleich bleiben würde, wenn man beide durch Moleküle
mit dem doppelten Radius ersetzte, im selben Wasser bei derselben Temperatur, und erklären Sie,
```
Proposed:
```tex
Geschwindigkeitskonstante steigen, fallen oder gleich bleiben würde, wenn man beide im selben Wasser
bei derselben Temperatur durch Moleküle mit dem doppelten Radius ersetzte, und erklären Sie,
```
Reason: the conditions trail after the verb of the "wenn" clause.

**F90** · Where: ch12_02_practice.tex:28–29 · Severity: suggestion · Pattern: G
Now:
```tex
(a) Berechnen Sie seinen Stokes-Einstein-Radius unter der Annahme von Wasser bei
\SI{\val{s122-p3-Ta}}{\kelvin}, wo
```
Proposed:
```tex
(a) Berechnen Sie seinen Stokes-Einstein-Radius; nehmen Sie dazu Wasser bei
\SI{\val{s122-p3-Ta}}{\kelvin} an, wo
```
Reason: "unter der Annahme von Wasser" renders "assuming water" as a noun phrase.

**F91** · Where: ch12_02_practice.tex:40–43 · Severity: suggestion · Pattern: B
Now:
```tex
$k[\mathrm{H^+}][\mathrm{Saccharose}]$, mit
$k=\val{s122-p7-k-m}\times10^{\val{s122-p7-k-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$ in Wasser bei
\SI{\val{s122-c30}}{\degreeCelsius} (\SI{\val{s122-se-T30}}{\kelvin}), wo die Viskosität von Wasser
\SI{\val{s122-se-eta30}}{\milli\pascal\second} beträgt.
```
Proposed:
```tex
$k[\mathrm{H^+}][\mathrm{Saccharose}]$. In Wasser bei
\SI{\val{s122-c30}}{\degreeCelsius} (\SI{\val{s122-se-T30}}{\kelvin}), wo die Viskosität von Wasser
\SI{\val{s122-se-eta30}}{\milli\pascal\second} beträgt, ist
$k=\val{s122-p7-k-m}\times10^{\val{s122-p7-k-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$.
```
Reason: the value of $k$ trails in a "mit …" tail after the verb, with two more values behind it.

### ch12_02_solutions.tex

**F92** · Where: ch12_02_solutions.tex:83–84 · Severity: should-fix · Pattern: B
Now:
```tex
Die Hydrolyse ist durch ihren chemischen Schritt begrenzt, die Barriere, die ein Zusammentreffen
überwinden muss, und nicht dadurch, wie oft sich die Partner treffen.}
```
Proposed:
```tex
Die Hydrolyse ist nicht dadurch begrenzt, wie oft sich die Partner treffen, sondern durch ihren
chemischen Schritt, die Barriere, die bei einem Zusammentreffen zu überwinden ist.}
```
Reason: the apposition splits "durch …" from "und nicht dadurch"; "die ein Zusammentreffen überwinden muss" can be read either way round.

**F93** · Where: ch12_02_solutions.tex:92 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\val{s122-p5-ratio}$, zu jeder Zeit derselbe Wert.}
```
Proposed:
```tex
${}=\val{s122-p5-ratio}$; dieser Wert ist zu jeder Zeit derselbe.}
```
Reason: trailing apposition after a result.

**F94** · Where: ch12_02_solutions.tex:127 · Severity: should-fix · Pattern: C
Now:
```tex
Werts in der Mitte, der die Fläche, die Stoffmenge an B, konstant hält.
```
Proposed:
```tex
Werts in der Mitte. Mit diesem Abfall bleibt die Fläche, also die Stoffmenge an B, konstant.
```
Reason: "der" can point to "Abfall" or "Wert", and an apposition sits inside the relative clause.

**F95** · Where: ch12_02_solutions.tex:128–129 · Severity: suggestion · Pattern: B
Now:
```tex
(d) Die zweite Ableitung aus (b) ist null, wo die Klammer verschwindet,
$x^2/(4D^2t^2)=1/(2Dt)$, das heißt, wo $x^2=2Dt$ ist, bei $x=\pm(2Dt)^{1/2}=\pm x_\mathrm{rms}$.
```
Proposed:
```tex
(d) Die zweite Ableitung aus (b) ist null, wo die Klammer verschwindet, also wo
$x^2/(4D^2t^2)=1/(2Dt)$ und damit $x^2=2Dt$ ist; das ist bei $x=\pm(2Dt)^{1/2}=\pm x_\mathrm{rms}$ der Fall.
```
Reason: three formulas in a row of comma-bound appositions, the last one with no verb.

**F96** · Where: ch12_02_solutions.tex:146–147 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Mit $d_\mathrm{AB}=r_\mathrm{A}+r_\mathrm{B}$ und, nach der
Stokes-Einstein-Beziehung,
```
Proposed:
```tex
(a) Mit $d_\mathrm{AB}=r_\mathrm{A}+r_\mathrm{B}$ und dem aus der
Stokes-Einstein-Beziehung folgenden
```
Reason: "und, nach der …," splits the "mit" phrase from its second object.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 5 | 10 | 15 |
| B trailing appositions, formulas or values misplaced (§3c) | 16 | 24 | 40 |
| C nested relatives, participle chains, ambiguous pronouns | 9 | 9 | 18 |
| D calques | 0 | 2 | 2 |
| E English information order | 5 | 12 | 17 |
| F same stem twice | 0 | 0 | 0 |
| G nominal style | 1 | 3 | 4 |
| **Total** | **36** | **60** | **96** |

Paragraphs: 135 units (prose blocks of the two sections and the opener, captions, boxes, and each practice item,
challenge and solution counted once; counted by script, as in Chapter 10). 29 contain at least one should-fix:
**21.5 %**. With suggestions, 64 units (47.4 %) carry a flag. By file, the running text of 12.2 carries the most
should-fix flags (17), then 12.1 (12); practice and solutions together have 7.

Not flagged on purpose: the book's "wir"/"Sie" register; locked terms ("Stoffmengenstromdichte", "Irrfahrt",
"Haftbedingung"/"Gleitbedingung" as used); appositions of a value directly after its noun ("der Gradient der
Konzentration", "dem Diffusionskoeffizienten von Sauerstoff in Wasser, …"), which §3c allows; short "die die"
relatives that read normally ("die Energie, die die Moleküle tragen"); "wahrscheinlich häufiger" in 12.2, which
matches the English "probably become more frequent"; and many sentences I would merely phrase differently. Outside
this role, for the language checker: the caption of Figure 12.3 (`ch12_02.tex:171`) has a semicolon after
"(durchgezogen)" where a comma belongs (the English has commas). "viermal" (`ch12_02.tex:79`) and "dreimal"
(`ch12_02_solutions.tex:167`) are typed number words, as in the English ("four times", "three times"); no
fluency issue.

## Verdict

Chapter 12 is correct, terminologically clean German that a German professor of physical chemistry follows without
trouble, but in about one paragraph in five it still reads like a careful translation. As in Chapter 10, the main
fault is English placement: units, values and formulas trailing after the verb or after a displayed equation (§3c,
P3, P4), more than two flags in five. Next come relative clauses that the OS sample would now reject (a section
as subject, "die die" readable both ways, "der" with two masculine antecedents) and ", und" chains in which the
second clause first seems to belong to a subordinate clause. The stiffness clusters in the number-carrying prose
of 12.2 (Stokes–Einstein, diffusion control, the cell); the derivations and most solutions read naturally.

## For OS

1. **F31** (`ch12_01_practice.tex`, Ü12.4): the English says "(b) at … bar, both at … K, as in a high-pressure
   cell", which leaves open whether the cell refers to (b) or to both parts. I attached it to (b), the high-pressure
   case; if the English means both, leave the German as it is.
2. **F83** (`ch12_02.tex`, H⁺ + OH⁻): "Erstens … Zweitens" is not in the English, which joins the two parts with
   "and" after "The accepted explanation has two parts". The words only mark the announced two parts.
