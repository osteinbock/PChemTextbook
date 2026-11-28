# Fluency flags, Chapter 11 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md` (sections A and C, kinetics rows), CLAUDE.md rules 1–3,
  `translations/de/checks/ch10/fluency_sample_os.md` (OS's judgment of the Chapter 10 pilot: no rewrite may leave a
  relative pronoun that can point to two nouns or be read as subject and object)
- Files read (German first, as they stand in the working copy today, uncommitted edits included; English only
  afterward to confirm meaning): `translations/de/src/ch11_opener.tex`, `ch11_01.tex` … `ch11_03.tex`,
  `ch11_01_practice.tex` … `ch11_03_practice.tex`, `ch11_01_solutions.tex` … `ch11_03_solutions.tex`; English
  counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks.
  A Python script checked that each **Now** is an exact substring that occurs exactly once in its file, computed the
  line numbers given under **Where**, and checked that each **Proposed** keeps every `\val`, `\SI`, `\ref`, `\label`,
  `\term` and `\engl` of its **Now** and types no digit that its **Now** does not contain (all 181 pass; the only
  digits the script reported are the subscript of the formula $\mathrm{HBrO_2}$ in F154 and F162, which name the
  species instead of a pronoun and are not values).
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains and pronouns that can point to two nouns; (D) calques;
  (E) English information order; (F) the same stem twice; (G) nominal style.
- Pronoun rule (v0.2): every proposal was read once more for relative and personal pronouns. Where a rewrite would
  have left a pronoun with two possible referents, the noun is repeated or the sentence is built without a pronoun.

## Flags

### ch11_01.tex

**F1** · Where: ch11_01.tex:9 · Severity: suggestion · Pattern: B
Now:
```tex
abstrahieren, $\mathrm{F}+\mathrm{CH_4}\rightarrow\mathrm{HF}+\mathrm{CH_3}$. Bei
```
Proposed:
```tex
abstrahieren ($\mathrm{F}+\mathrm{CH_4}\rightarrow\mathrm{HF}+\mathrm{CH_3}$). Bei
```
Reason: the reaction equation trails after the verb as a comma apposition.

**F2** · Where: ch11_01.tex:19–20 · Severity: should-fix · Pattern: B
Now:
```tex
mitbringen muss, und der präexponentielle Faktor gibt an, wie oft sich die Moleküle treffen,
beschränkt auf den Anteil der Begegnungen in brauchbarer Orientierung.
```
Proposed:
```tex
mitbringen muss. Der präexponentielle Faktor gibt an, wie oft sich die Moleküle treffen, wobei
nur der Anteil der Begegnungen in brauchbarer Orientierung zählt.
```
Reason: the trailing participle "beschränkt auf" has no noun to attach to; the reader cannot tell what is restricted.

**F3** · Where: ch11_01.tex:22–23 · Severity: suggestion · Pattern: A
Now:
```tex
heißt, und die freie Enthalpie dieser Konfiguration über der der Reaktanten legt die
Geschwindigkeitskonstante fest.
```
Proposed:
```tex
heißt. Um wie viel die freie Enthalpie dieses Übergangszustands die der Reaktanten übersteigt, legt die
Geschwindigkeitskonstante fest.
```
Reason: ", und" adds the main point of the paragraph to a relative clause; "über der der" is a stiff noun chain.

**F4** · Where: ch11_01.tex:29–30 · Severity: suggestion · Pattern: B
Now:
```tex
geben wir jedem seinen eigenen Stoßdurchmesser, $d_\mathrm{A}$ und
$d_\mathrm{B}$, wobei
```
Proposed:
```tex
geben wir jedem seinen eigenen Stoßdurchmesser ($d_\mathrm{A}$ und
$d_\mathrm{B}$), wobei
```
Reason: comma apposition of symbols; in parentheses at the noun (§3c).

**F5** · Where: ch11_01.tex:31 · Severity: suggestion · Pattern: B
Now:
```tex
um die halbe Summe der beiden Durchmesser voneinander entfernt, den Stoßdurchmesser des Paares,
```
Proposed:
```tex
um die halbe Summe der beiden Durchmesser voneinander entfernt. Diesen Abstand nennen wir den Stoßdurchmesser des Paares,
```
Reason: the accusative apposition after "entfernt" reads as an English afterthought.

**F6** · Where: ch11_01.tex:42 · Severity: suggestion · Pattern: B
Now:
```tex
über die Maxwell-Boltzmann-Verteilungen beider Moleküle, Gl.~\ref{eq-ch01-spd-mb}, so erhalten wir
```
Proposed:
```tex
über die Maxwell-Boltzmann-Verteilungen beider Moleküle (Gl.~\ref{eq-ch01-spd-mb}), so erhalten wir
```
Reason: an equation reference set off by commas reads as a further object.

**F7** · Where: ch11_01.tex:55–58 · Severity: suggestion · Pattern: B
Now:
```tex
reduzierte Masse gleich $m/2$, und Gl.~\ref{eq-ch11-cls-vrel} wird zu
$(16k_\mathrm{B}T/(\pi m))^{1/2}$, dem $\sqrt{2}$-Fachen der mittleren Geschwindigkeit aus
Gl.~\ref{eq-ch01-spd-vmean} (mit $R/M=k_\mathrm{B}/m$), also zum Ergebnis von
Abschnitt~\ref{sec-ch01-speeds}.
```
Proposed:
```tex
reduzierte Masse gleich $m/2$, und Gl.~\ref{eq-ch11-cls-vrel} wird zu
$(16k_\mathrm{B}T/(\pi m))^{1/2}$. Das ist das $\sqrt{2}$-Fache der mittleren Geschwindigkeit aus
Gl.~\ref{eq-ch01-spd-vmean} (mit $R/M=k_\mathrm{B}/m$) und damit das Ergebnis von
Abschnitt~\ref{sec-ch01-speeds}.
```
Reason: two dative appositions in a row after "wird zu".

**F8** · Where: ch11_01.tex:69–70 · Severity: should-fix · Pattern: C
Now:
```tex
Reaktionsgeschwindigkeit, in Teilchendichten geschrieben als
$k(N_\mathrm{F}/V)(N_\mathrm{CH_4}/V)$ (Abschnitt~\ref{sec-ch10-rates}), gleich dieser Zahl,
```
Proposed:
```tex
Reaktionsgeschwindigkeit $k(N_\mathrm{F}/V)(N_\mathrm{CH_4}/V)$ (in Teilchendichten geschrieben,
Abschnitt~\ref{sec-ch10-rates}) gleich dieser Zahl,
```
Reason: a participle insertion with a formula separates "wäre die Reaktionsgeschwindigkeit" from "gleich".

**F9** · Where: ch11_01.tex:88–89 · Severity: should-fix · Pattern: C
Now:
```tex
Wir bezeichnen mit $E_\mathrm{min}$ die kleinste molare Energie der
Annäherung entlang der Verbindungslinie der Mittelpunkte, die ein reaktiver Stoß mitbringen muss;
```
Proposed:
```tex
Wir bezeichnen mit $E_\mathrm{min}$ die kleinste molare Energie, die ein reaktiver Stoß bei der
Annäherung entlang der Verbindungslinie der Mittelpunkte mitbringen muss;
```
Reason: "die" first attaches to the nearer "Verbindungslinie"; the relative clause belongs to "Energie".

**F10** · Where: ch11_01.tex:91–93 · Severity: should-fix · Pattern: E
Now:
```tex
ist der Anteil aller Stöße (schnelle Paare stoßen
häufiger und zählen deshalb mehr), deren Energie entlang der Verbindungslinie der Mittelpunkte diese
Schwelle übersteigt, gleich dem Exponentialfaktor
```
Proposed:
```tex
ist der Anteil aller Stöße, deren Energie entlang der
Verbindungslinie der Mittelpunkte diese Schwelle übersteigt, gleich dem Exponentialfaktor (schnelle
Paare stoßen häufiger und zählen deshalb mehr)
```
Reason: the parenthesis splits "Stöße" from its relative clause "deren", inside a long "ist … gleich" bracket.

**F11** · Where: ch11_01.tex:98–100 · Severity: suggestion · Pattern: B
Now:
```tex
Der Anteil der Stöße, deren gesamte
Relativenergie, die seitliche Bewegung eingeschlossen, $E_\mathrm{min}$ übersteigt, ist eine andere
Größe, größer und von anderer Form (\ref{chl-ch11-cls-fullenergy}).
```
Proposed:
```tex
Der Anteil der Stöße, deren gesamte
Relativenergie (die seitliche Bewegung eingeschlossen) $E_\mathrm{min}$ übersteigt, ist eine andere
Größe; er ist größer und hat eine andere Form (\ref{chl-ch11-cls-fullenergy}).
```
Reason: comma insertion inside the relative clause, then a verbless adjective tail.

**F12** · Where: ch11_01.tex:105–106 · Severity: suggestion · Pattern: D
Now:
```tex
Angenommen, jedes zusätzliche $RT$ an benötigter
Energie teilt die Zahl
```
Proposed:
```tex
Nehmen wir an, jedes zusätzliche $RT$ an benötigter
Energie teile die Zahl
```
Reason: "Angenommen, …" renders "Suppose that" and waits for a consequence that never comes.

**F13** · Where: ch11_01.tex:108–110 · Severity: should-fix · Pattern: B
Now:
```tex
Oberhalb der Energie null liegen alle Stöße, ein Anteil von 1; oberhalb von
$E_\mathrm{min}$ liegt also 1, für jedes $RT$ in $E_\mathrm{min}$ einmal durch $\mathrm{e}$ geteilt,
und das ist der Faktor $\exp(-E_\mathrm{min}/(RT))$ selbst.
```
Proposed:
```tex
Oberhalb der Energie null liegen alle Stöße, also der Anteil 1. Oberhalb von
$E_\mathrm{min}$ liegt daher der Anteil 1, für jedes $RT$ in $E_\mathrm{min}$ einmal durch $\mathrm{e}$ geteilt;
das ist der Faktor $\exp(-E_\mathrm{min}/(RT))$ selbst.
```
Reason: "liegt also 1" makes a bare number the subject; the reader has to reconstruct "der Anteil".

**F14** · Where: ch11_01.tex:114–117 · Severity: suggestion · Pattern: G
Now:
```tex
Wir setzen ihr
$E_\mathrm{min}$ gleich der Aktivierungsenergie aus der Datenbewertung gemessener
Geschwindigkeitskonstanten durch das \engl{Jet Propulsion Laboratory} (JPL) der NASA, das auch
Tabelle~\ref{tab-ch11-cls-steric} liefert:
```
Proposed:
```tex
Wir setzen ihr
$E_\mathrm{min}$ gleich der Aktivierungsenergie, die das \engl{Jet Propulsion Laboratory} (JPL) der
NASA in seiner Bewertung gemessener Geschwindigkeitskonstanten empfiehlt (vom JPL stammt auch
Tabelle~\ref{tab-ch11-cls-steric}):
```
Reason: four stacked genitive and prepositional phrases ("aus der Datenbewertung … durch das …"); "empfohlen" is the
term base's word for "evaluated".

**F15** · Where: ch11_01.tex:131 · Severity: suggestion · Pattern: B
Now:
```tex
$\val{s111-f308-m}\times10^{\val{s111-f308-e}}$, \val{s111-f-pct}\,\% mehr, während die
```
Proposed:
```tex
$\val{s111-f308-m}\times10^{\val{s111-f308-e}}$, also \val{s111-f-pct}\,\% mehr, während die
```
Reason: two values side by side with only a comma read as a list.

**F16** · Where: ch11_01.tex:132–134 · Severity: suggestion · Pattern: E
Now:
```tex
Für
eine stärkere Erwärmung, auf \SI{\val{s111-fig-Thot}}{\kelvin}, und für einen ganzen Bereich von
Schwellen zeigt Abbildung~\ref{fig-ch11-cls-energy} den Vergleich.
```
Proposed:
```tex
Abbildung~\ref{fig-ch11-cls-energy} zeigt
den Vergleich für eine stärkere Erwärmung auf \SI{\val{s111-fig-Thot}}{\kelvin} und für einen ganzen
Bereich von Schwellen.
```
Reason: a fronted prepositional phrase with an inserted value; the figure is the known element and goes first.

**F17** · Where: ch11_01.tex:167–169 · Severity: should-fix · Pattern: A
Now:
```tex
Wir nehmen harte Kugeln an, zwischen denen vor dem Kontakt keine Kräfte wirken, und eine Reaktion
immer dann, wenn die Energie der Annäherung entlang der Verbindungslinie der Mittelpunkte
$E_\mathrm{min}$ erreicht.
```
Proposed:
```tex
Wir nehmen harte Kugeln an, zwischen denen vor dem Kontakt keine Kräfte wirken. Ein Paar soll
immer dann reagieren, wenn die Energie der Annäherung entlang der Verbindungslinie der Mittelpunkte
$E_\mathrm{min}$ erreicht.
```
Reason: "nehmen … an … und eine Reaktion immer dann" is an English zeugma; the second object has no verb.

**F18** · Where: ch11_01.tex:185–186 · Severity: suggestion · Pattern: C
Now:
```tex
Sie ist das Produkt aus der Geschwindigkeit und dem Kosinus des
Winkels und trägt daher die mit dem Quadrat des Kosinus multiplizierte Energie $E$, also
```
Proposed:
```tex
Sie ist das Produkt aus der Geschwindigkeit und dem Kosinus des
Winkels und trägt daher die Energie $E$ mal das Quadrat des Kosinus, also
```
Reason: a participle chain before the noun ("die mit dem Quadrat des Kosinus multiplizierte Energie").

**F19** · Where: ch11_01.tex:207–209 · Severity: suggestion · Pattern: B
Now:
```tex
Sein Exponent, eine Energie in
$\mathrm{J\,mol^{-1}}$ geteilt durch $RT$ in $\mathrm{J\,K^{-1}\,mol^{-1}}\times\mathrm{K}$, ist
eine reine Zahl, wie es ein Exponent sein muss.
```
Proposed:
```tex
Sein Exponent ist eine Energie in
$\mathrm{J\,mol^{-1}}$, geteilt durch $RT$ in $\mathrm{J\,K^{-1}\,mol^{-1}}\times\mathrm{K}$, und damit
eine reine Zahl, wie es ein Exponent sein muss.
```
Reason: a 15-word apposition with units separates subject and verb.

**F20** · Where: ch11_01.tex:212 · Severity: suggestion · Pattern: B
Now:
```tex
Multiplizieren wir die Geschwindigkeitskonstante der Stöße, $\sigma v_\mathrm{rel}$, mit dem Anteil
```
Proposed:
```tex
Multiplizieren wir die Geschwindigkeitskonstante $\sigma v_\mathrm{rel}$ der Stöße mit dem Anteil
```
Reason: §3c: the formula names "Geschwindigkeitskonstante" and stands at it.

**F21** · Where: ch11_01.tex:233–234 · Severity: suggestion · Pattern: D
Now:
```tex
verschöbe aber den von
$\mathrm{F}+\mathrm{CH_4}$ von etwa
```
Proposed:
```tex
verschöbe aber den sterischen Faktor
der Reaktion $\mathrm{F}+\mathrm{CH_4}$ von etwa
```
Reason: "den von … von etwa" renders "that of"; the double "von" makes the reader look for the noun.

**F22** · Where: ch11_01.tex:241–243 · Severity: should-fix · Pattern: B
Now:
```tex
Wie weit sie
zurückbleiben, drücken wir durch den \term{sterischen Faktor} $P=A/\dechelfAstoss$ aus, das
Verhältnis des gemessenen präexponentiellen Faktors zum vorhergesagten, sodass
```
Proposed:
```tex
Wie weit sie
zurückbleiben, drücken wir durch den \term{sterischen Faktor} $P=A/\dechelfAstoss$ aus. Er ist das
Verhältnis des gemessenen präexponentiellen Faktors zum vorhergesagten, sodass
```
Reason: the definition trails after the verb particle "aus" as an apposition.

**F23** · Where: ch11_01.tex:298–300 · Severity: suggestion · Pattern: G
Now:
```tex
$\dechelfAstoss=\val{s111-w-Acoll-m}\times10^{\val{s111-w-Acoll-e}}\ \kcm$, und die Umrechnung aus
Abschnitt~\ref{sec-ch10-rates}, Multiplikation mit $N_\mathrm{A}$ und Division durch
\SI{\val{s111-cm3L}}{\centi\metre\cubed\per\litre}, ergibt
```
Proposed:
```tex
$\dechelfAstoss=\val{s111-w-Acoll-m}\times10^{\val{s111-w-Acoll-e}}\ \kcm$. Rechnen wir nach
Abschnitt~\ref{sec-ch10-rates} um, multiplizieren also mit $N_\mathrm{A}$ und teilen durch
\SI{\val{s111-cm3L}}{\centi\metre\cubed\per\litre}, so erhalten wir
```
Reason: a nominal apposition ("Multiplikation … und Division …") between subject and verb.

**F24** · Where: ch11_01.tex:324 · Severity: suggestion · Pattern: A
Now:
```tex
einen Faktor \val{s111-fch4-f298unc} genau an, und wenn $A$ ebenso unsicher ist, könnte der
```
Proposed:
```tex
einen Faktor \val{s111-fch4-f298unc} genau an. Ist $A$ ebenso unsicher, so könnte der
```
Reason: a fact and a conditional conclusion joined by ", und wenn".

**F25** · Where: ch11_01.tex:339–340 · Severity: suggestion · Pattern: B
Now:
```tex
denn eine Mantisse über der Quadratwurzel aus 10, etwa
\val{s111-sqrt10}, liegt
```
Proposed:
```tex
denn eine Mantisse über der Quadratwurzel aus 10 (etwa
\val{s111-sqrt10}) liegt
```
Reason: value apposition between subject and verb.

**F26** · Where: ch11_01.tex:348–350 · Severity: suggestion · Pattern: E
Now:
```tex
Die drei
Reaktionen stehen in Tabelle~\ref{tab-ch11-cls-steric} nebeneinander, mit allen drei gemessenen
präexponentiellen Faktoren aus einer Datenbewertung.
```
Proposed:
```tex
Tabelle~\ref{tab-ch11-cls-steric}
stellt die drei Reaktionen nebeneinander; alle drei gemessenen präexponentiellen Faktoren stammen aus
einer Datenbewertung.
```
Reason: the "mit"-tail carries a separate statement.

**F27** · Where: ch11_01.tex:395 · Severity: suggestion · Pattern: C
Now:
```tex
dass ein Angreifer, der selbst orientiert sein muss, wie das Hydroxylradikal, die meisten
```
Proposed:
```tex
dass ein Angreifer wie das Hydroxylradikal, der selbst orientiert sein muss, die meisten
```
Reason: the example "wie das Hydroxylradikal" is inserted after the relative clause; at the noun it reads at once.
("der" can only be "Angreifer"; "Hydroxylradikal" is neuter.)

**F28** · Where: ch11_01.tex:405–407 · Severity: suggestion · Pattern: B
Now:
```tex
Bei einer
Atomübertragung wie $\mathrm{F}+\mathrm{H_2}\rightarrow\mathrm{HF}+\mathrm{H}$, mit den drei Atomen
auf einer Linie, hängt die potentielle Energie nur von zwei Abständen ab.
```
Proposed:
```tex
Liegen bei einer
Atomübertragung wie $\mathrm{F}+\mathrm{H_2}\rightarrow\mathrm{HF}+\mathrm{H}$ die drei Atome
auf einer Linie, so hängt die potentielle Energie nur von zwei Abständen ab.
```
Reason: the condition is an English "with"-insertion; German states it as a clause.

**F29** · Where: ch11_01.tex:411–413 · Severity: suggestion · Pattern: F
Now:
```tex
zeigt eine
solche Karte für eine Modellreaktion, $\mathrm{A}+\mathrm{BC}\rightarrow\mathrm{AB}+\mathrm{C}$, als
Höhenlinienkarte.
```
Proposed:
```tex
zeigt eine
solche Fläche für eine Modellreaktion $\mathrm{A}+\mathrm{BC}\rightarrow\mathrm{AB}+\mathrm{C}$ als
Höhenlinienkarte.
```
Reason: "eine solche Karte … als Höhenlinienkarte" repeats the stem; the equation needs no commas at its noun.

**F30** · Where: ch11_01.tex:439 · Severity: suggestion · Pattern: B
Now:
```tex
\term{Reaktionskoordinate}, der gestrichelte Weg in Abbildung~\ref{fig-ch11-cls-surface}(a).
```
Proposed:
```tex
\term{Reaktionskoordinate} (der gestrichelte Weg in Abbildung~\ref{fig-ch11-cls-surface}(a)).
```
Reason: trailing apposition after the defined term.

**F31** · Where: ch11_01.tex:444–445 · Severity: suggestion · Pattern: B
Now:
```tex
ist der Schnitt entlang der Reaktionskoordinate,
Abbildung~\ref{fig-ch11-cls-surface}(b), und die Höhe des Passes über dem Tal der Reaktanten liegt
```
Proposed:
```tex
ist der Schnitt entlang der Reaktionskoordinate
(Abbildung~\ref{fig-ch11-cls-surface}(b)). Die Höhe des Passes über dem Tal der Reaktanten liegt
```
Reason: a figure reference as apposition, then a new statement chained with ", und".

**F32** · Where: ch11_01.tex:454–457 · Severity: should-fix · Pattern: B
Now:
```tex
beträgt die Schwelle,
$R\times\SI{\val{s111-EoR-fh2}}{\kelvin}$ ${}=\SI{\val{s111-fh2-Emin}}{\kilo\joule\per\mole}$, etwa
\val{s111-fh2-pct}\,\% der Bindungsenthalpie des Wasserstoffmoleküls,
\SI{\val{s111-HH}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
liegt die Schwelle bei
$R\times\SI{\val{s111-EoR-fh2}}{\kelvin}$ ${}=\SI{\val{s111-fh2-Emin}}{\kilo\joule\per\mole}$; das sind etwa
\val{s111-fh2-pct}\,\% der Bindungsenthalpie des Wasserstoffmoleküls
(\SI{\val{s111-HH}}{\kilo\joule\per\mole}).
```
Reason: two value appositions in one sentence; "beträgt die Schwelle, X, etwa Y" puts two numbers in a row.

**F33** · Where: ch11_01.tex:484–485 · Severity: should-fix · Pattern: B
Now:
```tex
\term{freie Aktivierungsenthalpie}, die freie Enthalpie des Übergangszustands über der der
Reaktanten, pro Mol.
```
Proposed:
```tex
\term{freie Aktivierungsenthalpie}; sie gibt an, um wie viel die freie Enthalpie des
Übergangszustands pro Mol über der der Reaktanten liegt.
```
Reason: a verbless apposition with a dangling "pro Mol" tail.

**F34** · Where: ch11_01.tex:490–492 · Severity: should-fix · Pattern: B
Now:
```tex
$\val{s111-kTh-m}\times10^{\val{s111-kTh-e}}\ \mathrm{s^{-1}}$, die Geschwindigkeitskonstante eines
Passes, der keine freie Enthalpie kostet. Ihr Kehrwert, $h/(k_\mathrm{B}T)$, etwa
\SI{\val{s111-tcross-ps}}{\pico\second}, ist dann die Lebensdauer $1/k$ des Reaktanten.
```
Proposed:
```tex
$\val{s111-kTh-m}\times10^{\val{s111-kTh-e}}\ \mathrm{s^{-1}}$; das ist die Geschwindigkeitskonstante eines
Passes, der keine freie Enthalpie kostet. Ihr Kehrwert $h/(k_\mathrm{B}T)$ von etwa
\SI{\val{s111-tcross-ps}}{\pico\second} ist dann die Lebensdauer $1/k$ des Reaktanten.
```
Reason: the first sentence ends on a trailing apposition; the second puts formula and value as two appositions
between subject and verb.

**F35** · Where: ch11_01.tex:495–496 · Severity: suggestion · Pattern: B
Now:
```tex
\term{Aktivierungsentropie} zerlegen,
$\Delta^\ddagger G=\Delta^\ddagger H-T\Delta^\ddagger S$.
```
Proposed:
```tex
\term{Aktivierungsentropie} zerlegen:
$\Delta^\ddagger G=\Delta^\ddagger H-T\Delta^\ddagger S$.
```
Reason: the formula after the verb is the answer and needs a colon.

**F36** · Where: ch11_01.tex:519–520 · Severity: suggestion · Pattern: B
Now:
```tex
trägt der erste Term,
$\ln(k_\mathrm{B}T/h)=\ln T+\ln(k_\mathrm{B}/h)$, den Summanden $1/T$ zu
```
Proposed:
```tex
trägt der erste Term
$\ln(k_\mathrm{B}T/h)=\ln T+\ln(k_\mathrm{B}/h)$ den Summanden $1/T$ zu
```
Reason: §3c: the formula names "der erste Term".

**F37** · Where: ch11_01.tex:537–538 · Severity: should-fix · Pattern: D
Now:
```tex
Reaktanten, weniger Mikrozustände $W$ im Sinne von $S=k_\mathrm{B}\ln W$
(Abschnitt~\ref{sec-ch04-spontaneous}), und wir deuten es als engen Pass.
```
Proposed:
```tex
Reaktanten, also weniger Mikrozustände $W$ in $S=k_\mathrm{B}\ln W$
(Abschnitt~\ref{sec-ch04-spontaneous}). Wir deuten es als engen Pass.
```
Reason: "im Sinne von" (a calque the role file names), an apposition and an ", und wir" chain.

**F38** · Where: ch11_01.tex:546–547 · Severity: suggestion · Pattern: B
Now:
```tex
Der Entropiefaktor allein,
$\exp(\Delta^\ddagger S/R)=\val{s111-q-Sfac-m}\times10^{\val{s111-q-Sfac-e}}$, verlangsamt die
```
Proposed:
```tex
Der Entropiefaktor
$\exp(\Delta^\ddagger S/R)=\val{s111-q-Sfac-m}\times10^{\val{s111-q-Sfac-e}}$ allein verlangsamt die
```
Reason: the formula with its value names the factor; set off by commas it reads as a second subject.

**F39** · Where: ch11_01.tex:565–568 · Severity: should-fix · Pattern: B
Now:
```tex
Die gemessene Geschwindigkeitskonstante,
$\val{s111-q-kmeas-m}\times10^{\val{s111-q-kmeas-e}}\ \mathrm{s^{-1}}$, ist um
\val{s111-q-gap-pct}\,\% kleiner als dieser Eyring-Wert, ein Unterschied, den eine nur um
\SI{\val{s111-q-gap-kJ}}{\kilo\joule\per\mole} größere freie Aktivierungsenthalpie erklären würde.
```
Proposed:
```tex
Die gemessene Geschwindigkeitskonstante
$\val{s111-q-kmeas-m}\times10^{\val{s111-q-kmeas-e}}\ \mathrm{s^{-1}}$ ist um
\val{s111-q-gap-pct}\,\% kleiner als dieser Eyring-Wert. Diesen Unterschied würde eine freie
Aktivierungsenthalpie erklären, die nur um \SI{\val{s111-q-gap-kJ}}{\kilo\joule\per\mole} größer ist.
```
Reason: ", ein Unterschied, den" (the role file's example) with a value-laden participle chain before the noun.

**F40** · Where: ch11_01.tex:578–580 · Severity: should-fix · Pattern: B
Now:
```tex
Reaktantmoleküle, die durch Diffusion zueinander gelangt sind, hält das umgebende Lösungsmittel zusammen, der
\term{Lösungsmittelkäfig}, und sie stoßen viele Male miteinander, bevor eines von ihnen
hinausschlüpft.
```
Proposed:
```tex
Reaktantmoleküle, die durch Diffusion zueinander gelangt sind, hält das umgebende Lösungsmittel als
\term{Lösungsmittelkäfig} zusammen. Darin stoßen sie viele Male miteinander, bevor eines von ihnen
hinausschlüpft.
```
Reason: the defined term trails after "zusammen" as an apposition, then ", und sie" starts a new statement.

**F41** · Where: ch11_01.tex:585 · Severity: should-fix · Pattern: B
Now:
```tex
zueinander diffundieren, ein Fall, der \term{Diffusionskontrolle} heißt.
```
Proposed:
```tex
zueinander diffundieren. Diesen Fall nennen wir \term{Diffusionskontrolle}.
```
Reason: ", ein Fall, der" is the trailing apposition the role file names.

**F42** · Where: ch11_01.tex:588–589 · Severity: should-fix · Pattern: B
Now:
```tex
$\val{s111-kd-m}\times10^{\val{s111-kd-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$ fest, ein Wert, den
Abschnitt~\ref{sec-ch12-liquids} herleitet.
```
Proposed:
```tex
$\val{s111-kd-m}\times10^{\val{s111-kd-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$ fest;
Abschnitt~\ref{sec-ch12-liquids} leitet diesen Wert her.
```
Reason: ", ein Wert, den" after the verb particle (role file example); "den Abschnitt …" can also be misread.

**F43** · Where: ch11_01.tex:592–593 · Severity: suggestion · Pattern: B
Now:
```tex
Geschwindigkeitskonstante,
$\val{s111-hoh-m}\times10^{\val{s111-hoh-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$, liegt über der
```
Proposed:
```tex
Geschwindigkeitskonstante von
$\val{s111-hoh-m}\times10^{\val{s111-hoh-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$ liegt über der
```
Reason: comma apposition of a value between subject and verb.

### ch11_01_practice.tex

**F44** · Where: ch11_01_practice.tex:10–11 · Severity: suggestion · Pattern: B
Now:
```tex
(a) Berechnen Sie für Stickstoff bei
\SI{\val{s111-T}}{\kelvin}, mit $M=\SI{\val{s111-p1-MN2}}{\gram\per\mole}$, die Größe
```
Proposed:
```tex
(a) Berechnen Sie für Stickstoff ($M=\SI{\val{s111-p1-MN2}}{\gram\per\mole}$) bei
\SI{\val{s111-T}}{\kelvin} die Größe
```
Reason: the molar mass belongs to "Stickstoff" (§3c), not between temperature and object.

**F45** · Where: ch11_01_practice.tex:16 · Severity: suggestion · Pattern: B
Now:
```tex
mit der mittleren Geschwindigkeit des Wasserstoffs allein, $M=\SI{\val{s111-y-MH2}}{\gram\per\mole}$.
```
Proposed:
```tex
mit der mittleren Geschwindigkeit des Wasserstoffs allein ($M=\SI{\val{s111-y-MH2}}{\gram\per\mole}$).
```
Reason: trailing comma apposition of a formula.

**F46** · Where: ch11_01_practice.tex:21–22 · Severity: should-fix · Pattern: B
Now:
```tex
Massen von Sauerstoff, \SI{\val{s111-p7-MO}}{\gram\per\mole}, und Wasserstoff,
\SI{\val{s111-p7-MH}}{\gram\per\mole}.
```
Proposed:
```tex
Massen von Sauerstoff (\SI{\val{s111-p7-MO}}{\gram\per\mole}) und Wasserstoff
(\SI{\val{s111-p7-MH}}{\gram\per\mole}).
```
Reason: OS's R_H case (P3): comma appositions of values make "Sauerstoff, X, und Wasserstoff, Y" read as four items.

**F47** · Where: ch11_01_practice.tex:28–30 · Severity: should-fix · Pattern: B
Now:
```tex
Berechnen Sie für $\mathrm{OH}+\mathrm{CH_4}$, mit
$E_\mathrm{min}/R=\SI{\val{s111-EoR-oh}}{\kelvin}$, den Anteil der Stöße mit genügend Energie,
Gl.~\ref{eq-ch11-cls-frac}, bei dieser Temperatur und bei \SI{\val{s111-T}}{\kelvin}.
```
Proposed:
```tex
Berechnen Sie für $\mathrm{OH}+\mathrm{CH_4}$
($E_\mathrm{min}/R=\SI{\val{s111-EoR-oh}}{\kelvin}$) mit Gl.~\ref{eq-ch11-cls-frac} den Anteil der
Stöße mit genügend Energie bei dieser Temperatur und bei \SI{\val{s111-T}}{\kelvin}.
```
Reason: two comma insertions (a "mit" phrase and an equation reference) break the task into fragments.

**F48** · Where: ch11_01_practice.tex:32–33 · Severity: suggestion · Pattern: B
Now:
```tex
Wie groß muss $E_\mathrm{min}$, als Vielfaches
von $RT$, sein, damit
```
Proposed:
```tex
Wie groß muss $E_\mathrm{min}$ als Vielfaches
von $RT$ sein, damit
```
Reason: the commas strand "sein" after an English-style insertion.

**F49** · Where: ch11_01_practice.tex:37–38 · Severity: suggestion · Pattern: B
Now:
```tex
B--C-Bindung gezeichnet, mit Abständen in B--C-Bindungslängen und Energien in
B--C-Bindungsenergien über dem Tal der Reaktanten.
```
Proposed:
```tex
B--C-Bindung gezeichnet: Abstände in B--C-Bindungslängen, Energien in
B--C-Bindungsenergien über dem Tal der Reaktanten.
```
Reason: the "mit"-tail after the verb carries the actual information.

**F50** · Where: ch11_01_practice.tex:45–46 · Severity: should-fix · Pattern: C
Now:
```tex
Trehalose, ein Zucker, den manche Insekten und Pflanzen
anreichern, wenn sie austrocknen, ist in Wasser weit beständiger als Saccharose.
```
Proposed:
```tex
Manche Insekten und Pflanzen reichern den Zucker Trehalose
an, wenn sie austrocknen. Trehalose ist in Wasser weit beständiger als Saccharose.
```
Reason: apposition, relative clause and "wenn"-clause stand between subject and verb.

**F51** · Where: ch11_01_practice.tex:57 · Severity: should-fix · Pattern: E
Now:
```tex
$T\Delta^\ddagger S=\SI{\val{s111-p5-TdS}}{\kilo\joule\per\mole}$, die von Saccharose die Werte
```
Proposed:
```tex
$T\Delta^\ddagger S=\SI{\val{s111-p5-TdS}}{\kilo\joule\per\mole}$; für Saccharose betragen die Werte
```
Reason: in the English gapping "die von Saccharose" the reader first takes "die" as a relative pronoun for "Werte".

**F52** · Where: ch11_01_practice.tex:61–62 · Severity: suggestion · Pattern: E
Now:
```tex
lässt, wie stark jeder Faktor sie begünstigt oder benachteiligt, und das vorhergesagte Verhältnis
der Geschwindigkeitskonstanten.
```
Proposed:
```tex
lässt und wie stark jeder Faktor sie begünstigt oder benachteiligt. Bestimmen Sie auch das
vorhergesagte Verhältnis der Geschwindigkeitskonstanten.
```
Reason: two indirect questions and a noun object share one "Bestimmen Sie" (English list).

**F53** · Where: ch11_01_practice.tex:72–74 · Severity: suggestion · Pattern: B
Now:
```tex
(a) Zeigen Sie mit der Definition der
Aktivierungsenergie aus Abschnitt~\ref{sec-ch10-arrhenius},
$E_\mathrm{a}=RT^2\,\mathrm{d}\ln k/\mathrm{d}T$, dass
```
Proposed:
```tex
(a) Zeigen Sie mit der Definition
$E_\mathrm{a}=RT^2\,\mathrm{d}\ln k/\mathrm{d}T$ der Aktivierungsenergie
(Abschnitt~\ref{sec-ch10-arrhenius}), dass
```
Reason: P4: the formula follows a section reference instead of the noun "Definition".

**F54** · Where: ch11_01_practice.tex:78–81 · Severity: should-fix · Pattern: E
Now:
```tex
an. Bestimmen Sie $E_\mathrm{min}$ und den sterischen Faktor, der sich ergibt, wenn
$k=P\sigma v_\mathrm{rel}\exp(-E_\mathrm{min}/(RT))$ (Gl.~\ref{eq-ch11-cls-steric}) an die
Arrhenius-Form angepasst wird, ausgehend vom Wert $P=\val{s111-tab-ohch4-P}$ aus
Tabelle~\ref{tab-ch11-cls-steric}.}
```
Proposed:
```tex
an. Bestimmen Sie $E_\mathrm{min}$. Bestimmen Sie dann, ausgehend vom Wert $P=\val{s111-tab-ohch4-P}$ aus
Tabelle~\ref{tab-ch11-cls-steric}, den sterischen Faktor, der sich ergibt, wenn
$k=P\sigma v_\mathrm{rel}\exp(-E_\mathrm{min}/(RT))$ (Gl.~\ref{eq-ch11-cls-steric}) an die
Arrhenius-Form angepasst wird.}
```
Reason: the starting value, which the student needs first, trails after a relative and a "wenn" clause.

**F55** · Where: ch11_01_practice.tex:83 · Severity: suggestion · Pattern: B
Now:
```tex
Körpertemperatur, \SI{\val{s111-c2-C}}{\degreeCelsius} (\SI{\val{s111-c2-T}}{\kelvin}), nur langsam.
```
Proposed:
```tex
Körpertemperatur von \SI{\val{s111-c2-C}}{\degreeCelsius} (\SI{\val{s111-c2-T}}{\kelvin}) nur langsam.
```
Reason: comma apposition of values between "bei Körpertemperatur" and the verb's complement.

**F56** · Where: ch11_01_practice.tex:85–88 · Severity: should-fix · Pattern: E
Now:
```tex
zwischen \SI{\val{s111-T}}{\kelvin} und \SI{\val{s111-c2-T}}{\kelvin} als konstant an, und bestimmen
Sie den Faktor, um den die Eyring-Geschwindigkeitskonstante zwischen den beiden Temperaturen wächst,
und die Halbwertszeit bei \SI{\val{s111-c2-T}}{\kelvin}, ausgehend vom Eyring-Wert
$k=\val{s111-q-k-m}\times10^{\val{s111-q-k-e}}\ \mathrm{s^{-1}}$ bei \SI{\val{s111-T}}{\kelvin}.
```
Proposed:
```tex
zwischen \SI{\val{s111-T}}{\kelvin} und \SI{\val{s111-c2-T}}{\kelvin} als konstant an. Bestimmen
Sie, ausgehend vom Eyring-Wert
$k=\val{s111-q-k-m}\times10^{\val{s111-q-k-e}}\ \mathrm{s^{-1}}$ bei \SI{\val{s111-T}}{\kelvin}, den
Faktor, um den die Eyring-Geschwindigkeitskonstante zwischen den beiden Temperaturen wächst, und die
Halbwertszeit bei \SI{\val{s111-c2-T}}{\kelvin}.
```
Reason: a 60-word sentence whose given value comes last, after two tasks.

**F57** · Where: ch11_01_practice.tex:92–94 · Severity: should-fix · Pattern: C
Now:
```tex
(a) Zeigen Sie, dass der Anteil der Stöße, deren gesamte Relativenergie, nicht nur deren Teil
entlang der Verbindungslinie der Mittelpunkte, $E_\mathrm{min}$ übersteigt, gleich
$(1+E_\mathrm{min}/(RT))\exp(-E_\mathrm{min}/(RT))$ ist.
```
Proposed:
```tex
(a) Betrachten Sie die gesamte Relativenergie eines Stoßes, nicht nur ihren Teil entlang der
Verbindungslinie der Mittelpunkte. Zeigen Sie, dass der Anteil der Stöße, deren gesamte
Relativenergie $E_\mathrm{min}$ übersteigt, gleich
$(1+E_\mathrm{min}/(RT))\exp(-E_\mathrm{min}/(RT))$ ist.
```
Reason: an insertion inside a relative clause inside a "dass" clause; the verb "übersteigt" comes after 20 words.

**F58** · Where: ch11_01_practice.tex:96 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s111-T}}{\kelvin} aus, mit $E_\mathrm{min}/(RT)=\val{s111-Emin-oh-RT}$, und vergleichen Sie
```
Proposed:
```tex
\SI{\val{s111-T}}{\kelvin} mit $E_\mathrm{min}/(RT)=\val{s111-Emin-oh-RT}$ aus, und vergleichen Sie
```
Reason: the given value trails after the verb particle "aus".

### ch11_01_solutions.tex

**F59** · Where: ch11_01_solutions.tex:14–15 · Severity: suggestion · Pattern: B
Now:
```tex
Gl.~\ref{eq-ch11-cls-vrel}, pro Mol geschrieben als $[8RT/(\pi N_\mathrm{A}\mu)]^{1/2}$, ergibt
$v_\mathrm{rel}=\SI{\val{s111-p1-vrel}}{\metre\per\second}$, denselben Wert.
```
Proposed:
```tex
Gl.~\ref{eq-ch11-cls-vrel} in der molaren Form $[8RT/(\pi N_\mathrm{A}\mu)]^{1/2}$ ergibt
$v_\mathrm{rel}=\SI{\val{s111-p1-vrel}}{\metre\per\second}$, also denselben Wert.
```
Reason: participle insertion between subject and verb, then a bare accusative apposition.

**F60** · Where: ch11_01_solutions.tex:19–21 · Severity: suggestion · Pattern: A
Now:
```tex
Die reduzierte Masse liegt nahe an der Masse des leichten Partners, also
bestimmt das schnelle Wasserstoffmolekül die Relativgeschwindigkeit, und das schwere Fluoratom trägt
wenig dazu bei.
```
Proposed:
```tex
Die reduzierte Masse liegt nahe an der Masse des leichten Partners. Das schnelle
Wasserstoffmolekül bestimmt also die Relativgeschwindigkeit; das schwere Fluoratom trägt
wenig dazu bei.
```
Reason: reason, conclusion and contrast in one ", also …, und" chain.

**F61** · Where: ch11_01_solutions.tex:48–50 · Severity: suggestion · Pattern: E
Now:
```tex
Abschnitt~\ref{sec-ch10-arrhenius} fand für $k$ selbst bei derselben
Abkühlung den Faktor \val{s111-p2-ratio-iupac}, aus der Datenbewertung der IUPAC mit
$E_\mathrm{a}/R=\SI{\val{s111-EoR-iupac}}{\kelvin}$.
```
Proposed:
```tex
Mit der Datenbewertung der IUPAC
($E_\mathrm{a}/R=\SI{\val{s111-EoR-iupac}}{\kelvin}$) fand Abschnitt~\ref{sec-ch10-arrhenius} für $k$
selbst bei derselben Abkühlung den Faktor \val{s111-p2-ratio-iupac}.
```
Reason: the source of the number trails after the number; German names the basis first.

**F62** · Where: ch11_01_solutions.tex:74–77 · Severity: should-fix · Pattern: E
Now:
```tex
Diese Eyring-Geschwindigkeitskonstante
ergibt $t_{1/2}=\ln2/k$, mit
$1\ \text{Jahr}=\val{s111-yr-m}\times10^{\val{s111-yr-e}}\ \mathrm{s}$ also etwa
$\val{s111-p4-th-yr-m}\times10^{\val{s111-p4-th-yr-e}}$~Jahre.
```
Proposed:
```tex
Mit dieser Eyring-Geschwindigkeitskonstante
und $1\ \text{Jahr}=\val{s111-yr-m}\times10^{\val{s111-yr-e}}\ \mathrm{s}$ ergibt $t_{1/2}=\ln2/k$
etwa $\val{s111-p4-th-yr-m}\times10^{\val{s111-p4-th-yr-e}}$~Jahre.
```
Reason: "ergibt t = ln2/k, mit 1 Jahr = … also etwa …" puts the conversion between formula and result.

**F63** · Where: ch11_01_solutions.tex:78 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Der gemessene Wert, $\val{s111-p4-kmeas-m}\times10^{\val{s111-p4-kmeas-e}}\ \mathrm{s^{-1}}$, ist
```
Proposed:
```tex
(b) Der gemessene Wert $\val{s111-p4-kmeas-m}\times10^{\val{s111-p4-kmeas-e}}\ \mathrm{s^{-1}}$ ist
```
Reason: comma apposition of a value between subject and verb.

**F64** · Where: ch11_01_solutions.tex:89 · Severity: suggestion · Pattern: B
Now:
```tex
$\val{s111-p5-dHd}/\val{s111-RT}=+\val{s111-p5-lnH}$ bei, einen Faktor
```
Proposed:
```tex
$\val{s111-p5-dHd}/\val{s111-RT}=+\val{s111-p5-lnH}$ bei; das entspricht einem Faktor
```
Reason: accusative apposition after the verb particle "bei".

**F65** · Where: ch11_01_solutions.tex:92–94 · Severity: suggestion · Pattern: B
Now:
```tex
$-\val{s111-p5-TdSd}/\val{s111-RT}=\val{s111-p5-lnS}$ bei, einen Faktor
$\val{s111-p5-facS-m}\times10^{\val{s111-p5-facS-e}}$ zu ihren Ungunsten. Die Summe,
$\val{s111-p5-lnH}-\val{s111-p5-lnS-mag}=\val{s111-p5-ln}$, ergibt
```
Proposed:
```tex
$-\val{s111-p5-TdSd}/\val{s111-RT}=\val{s111-p5-lnS}$ bei, entsprechend einem Faktor
$\val{s111-p5-facS-m}\times10^{\val{s111-p5-facS-e}}$ zu ihren Ungunsten. Die Summe
$\val{s111-p5-lnH}-\val{s111-p5-lnS-mag}=\val{s111-p5-ln}$ ergibt
```
Reason: as F64, and the formula naming "Die Summe" needs no commas.

**F66** · Where: ch11_01_solutions.tex:100 · Severity: suggestion · Pattern: E
Now:
```tex
die Geschwindigkeitskonstante der Saccharose), in guter Übereinstimmung.}
```
Proposed:
```tex
die Geschwindigkeitskonstante der Saccharose); Vorhersage und Messung stimmen gut überein.}
```
Reason: "in guter Übereinstimmung" as a verbless tail renders "in good agreement".

**F67** · Where: ch11_01_solutions.tex:116–117 · Severity: suggestion · Pattern: B
Now:
```tex
Der sterische Faktor ist daher $A/(\sigma v_\mathrm{rel}\mathrm{e}^{1/2})$, der Wert aus
Tabelle~\ref{tab-ch11-cls-steric}, geteilt durch $\mathrm{e}^{1/2}=\val{s111-sqrte}$, also
```
Proposed:
```tex
Der sterische Faktor ist daher $A/(\sigma v_\mathrm{rel}\mathrm{e}^{1/2})$, also der Wert aus
Tabelle~\ref{tab-ch11-cls-steric}, geteilt durch $\mathrm{e}^{1/2}=\val{s111-sqrte}$:
```
Reason: three appositions in a row ("…, der Wert …, geteilt durch …, also …").

### ch11_02.tex

**F68** · Where: ch11_02.tex:27–29 · Severity: should-fix · Pattern: B
Now:
```tex
Reaktanten und Produkte bleiben jedoch dieselben, daher ändern sich
die freie Standardreaktionsenthalpie und mit ihr die Gleichgewichtskonstante,
$K=\exp(-\Delta_\mathrm{r}G^\circ/(RT))$ (Abschnitt~\ref{sec-ch08-constant}), nicht.
```
Proposed:
```tex
Reaktanten und Produkte bleiben jedoch dieselben. Daher ändern sich weder
die freie Standardreaktionsenthalpie noch mit ihr die Gleichgewichtskonstante
$K=\exp(-\Delta_\mathrm{r}G^\circ/(RT))$ (Abschnitt~\ref{sec-ch08-constant}).
```
Reason: the negation "nicht" stands alone after a formula apposition; the reader learns the point last.

**F69** · Where: ch11_02.tex:31–32 · Severity: should-fix · Pattern: D
Now:
```tex
Einer in einer anderen Phase, meist ein Feststoff in Kontakt mit einem Gas
oder einer Flüssigkeit, wirkt durch \term{heterogene Katalyse}.
```
Proposed:
```tex
Liegt er in einer anderen Phase vor, meist als Feststoff in Kontakt mit einem Gas
oder einer Flüssigkeit, so wirkt er durch \term{heterogene Katalyse}.
```
Reason: "Einer in einer anderen Phase" renders "One in a different phase"; German has no such elliptic subject.

**F70** · Where: ch11_02.tex:40 · Severity: should-fix · Pattern: B
Now:
```tex
(\SI{\val{s112-T30}}{\kelvin}) ist, ein Wert, den seine Autoren durch Auswertung früherer Messungen gewonnen haben.
```
Proposed:
```tex
(\SI{\val{s112-T30}}{\kelvin}) ist. Diesen Wert haben die Autoren der Quelle durch Auswertung früherer Messungen gewonnen.
```
Reason: ", ein Wert, den seine Autoren": trailing apposition, and "seine" seems to point to the rate constant.

**F71** · Where: ch11_02.tex:41–42 · Severity: suggestion · Pattern: B
Now:
```tex
nicht aber in der Bruttogleichung,
$\mathrm{Saccharose}+\mathrm{H_2O}\rightarrow\mathrm{Glucose}+\mathrm{Fructose}$, weil jedes
```
Proposed:
```tex
nicht aber in der Bruttogleichung
($\mathrm{Saccharose}+\mathrm{H_2O}\rightarrow\mathrm{Glucose}+\mathrm{Fructose}$), weil jedes
```
Reason: comma apposition of an equation before the "weil" clause.

**F72** · Where: ch11_02.tex:44 · Severity: suggestion · Pattern: B
Now:
```tex
(Abschnitt~\ref{sec-ch10-rates}), mit $k_\mathrm{eff}=k_\mathrm{H^+}[\mathrm{H^+}]$. In
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch10-rates}); dabei ist $k_\mathrm{eff}=k_\mathrm{H^+}[\mathrm{H^+}]$. In
```
Reason: a "mit"-tail after the section reference.

**F73** · Where: ch11_02.tex:46 · Severity: suggestion · Pattern: A
Now:
```tex
$10^{-\mathrm{pH}}\ \mathrm{mol\,L^{-1}}$, also ist bei pH~\val{s112-pH1} die Konstante
```
Proposed:
```tex
$10^{-\mathrm{pH}}\ \mathrm{mol\,L^{-1}}$. Bei pH~\val{s112-pH1} ist also die Konstante
```
Reason: rule, value and half-life in one ", also …, und" chain of 45 words.

**F74** · Where: ch11_02.tex:52–55 · Severity: should-fix · Pattern: B
Now:
```tex
Die unkatalysierte Konstante,
$\dechelfkunkat={\val{s112-knon-m}\times10^{\val{s112-knon-e}}}\ \mathrm{s^{-1}}$, ist die
Konstante, die Abschnitt~\ref{sec-ch11-collisions} für Saccharose in Wasser als $k$ schreibt, und
sie gilt bei \SI{\val{s112-c25}}{\degreeCelsius}.
```
Proposed:
```tex
Die unkatalysierte Konstante
$\dechelfkunkat={\val{s112-knon-m}\times10^{\val{s112-knon-e}}}\ \mathrm{s^{-1}}$ ist das $k$ aus
Abschnitt~\ref{sec-ch11-collisions} für Saccharose in Wasser und gilt bei
\SI{\val{s112-c25}}{\degreeCelsius}.
```
Reason: formula apposition, "Konstante … Konstante", and "die Abschnitt … schreibt" can be read with "die" as subject.

**F75** · Where: ch11_02.tex:55–57 · Severity: should-fix · Pattern: E
Now:
```tex
Bevor wir die beiden vergleichen, bringen wir die Geschwindigkeitskonstante $k_\mathrm{H^+}$ der Säurekatalyse mit der Form der Arrhenius-Gleichung für zwei Temperaturen
(Abschnitt~\ref{sec-ch10-arrhenius}) und der Aktivierungsenergie der säurekatalysierten Reaktion,
\SI{\val{s112-Ea}}{\kilo\joule\per\mole}, auf \SI{\val{s112-T25}}{\kelvin}.
```
Proposed:
```tex
Bevor wir die beiden vergleichen, rechnen wir die Geschwindigkeitskonstante $k_\mathrm{H^+}$ der Säurekatalyse auf \SI{\val{s112-T25}}{\kelvin} um. Dazu verwenden wir die Form der Arrhenius-Gleichung für zwei Temperaturen
(Abschnitt~\ref{sec-ch10-arrhenius}) und die Aktivierungsenergie der säurekatalysierten Reaktion von
\SI{\val{s112-Ea}}{\kilo\joule\per\mole}.
```
Reason: "bringen … auf 298 K" brackets 30 words of tools; the goal goes first, the tools second.

**F76** · Where: ch11_02.tex:62 · Severity: suggestion · Pattern: B
Now:
```tex
$k_\mathrm{eff}={\val{s112-kobs25-m}\times10^{\val{s112-kobs25-e}}}\ \mathrm{s^{-1}}$ ist, etwa das
```
Proposed:
```tex
$k_\mathrm{eff}={\val{s112-kobs25-m}\times10^{\val{s112-kobs25-e}}}\ \mathrm{s^{-1}}$ ist; das ist etwa das
```
Reason: trailing apposition after the verb.

**F77** · Where: ch11_02.tex:65–66 · Severity: suggestion · Pattern: B
Now:
```tex
${\val{s112-kobs7-m}\times10^{\val{s112-kobs7-e}}}\ \mathrm{s^{-1}}$, weniger als der unkatalysierte
Weg, und nahe dem Neutralpunkt tragen beide vergleichbar bei.
```
Proposed:
```tex
${\val{s112-kobs7-m}\times10^{\val{s112-kobs7-e}}}\ \mathrm{s^{-1}}$ und damit weniger als der unkatalysierte
Weg; nahe dem Neutralpunkt tragen beide vergleichbar bei.
```
Reason: a comparative apposition followed by ", und" with a new statement.

**F78** · Where: ch11_02.tex:96–98 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{\val{s112-dGlow}}{\kilo\joule\per\mole}$, von den
\SI{\val{s112-dGnon}}{\kilo\joule\per\mole} des unkatalysierten Passes
(Abbildung~\ref{fig-ch11-cat-profile}).
```
Proposed:
```tex
${}=\SI{\val{s112-dGlow}}{\kilo\joule\per\mole}$. Der unkatalysierte Pass liegt bei
\SI{\val{s112-dGnon}}{\kilo\joule\per\mole}
(Abbildung~\ref{fig-ch11-cat-profile}).
```
Reason: "…, von den 130 kJ/mol des Passes" is an English "out of" tail; two values in a row.

**F79** · Where: ch11_02.tex:105–106 · Severity: suggestion · Pattern: D
Now:
```tex
Die Absenkung ist eine scheinbare, die bei pH~\val{s112-pH1}
gilt, denn
```
Proposed:
```tex
Die Absenkung ist scheinbar und gilt bei pH~\val{s112-pH1},
denn
```
Reason: "eine scheinbare, die" renders "an apparent one that".

**F80** · Where: ch11_02.tex:119–121 · Severity: should-fix · Pattern: B
Now:
```tex
denselben Faktor, die Exponentialfunktion dieser Absenkung geteilt durch $RT$, für Saccharose bei
pH~\val{s112-pH1} etwa ${\val{s112-enh-m}\times10^{\val{s112-enh-e}}}$. Ihr Verhältnis,
$K=\khin/\krueck$ (Abschnitt~\ref{sec-ch10-sequence}), ändert sich nicht;
```
Proposed:
```tex
denselben Faktor. Dieser Faktor ist gleich der Exponentialfunktion der Absenkung geteilt durch $RT$ und beträgt für Saccharose bei
pH~\val{s112-pH1} etwa ${\val{s112-enh-m}\times10^{\val{s112-enh-e}}}$. Das Verhältnis
$K=\khin/\krueck$ der beiden Konstanten (Abschnitt~\ref{sec-ch10-sequence}) ändert sich nicht;
```
Reason: two appositions with a value after the verb; "Ihr Verhältnis" would point to "Absenkung" after a split, so
the noun is named.

**F81** · Where: ch11_02.tex:126–127 · Severity: suggestion · Pattern: A
Now:
```tex
mit der der Schritt zum Gleichgewicht relaxiert (Abschnitt~\ref{sec-ch10-sequence}), und beide
Summanden wachsen um denselben Faktor.
```
Proposed:
```tex
mit der der Schritt zum Gleichgewicht relaxiert (Abschnitt~\ref{sec-ch10-sequence}). Beide
Summanden wachsen um denselben Faktor.
```
Reason: the conclusion is chained to a relative clause with ", und".

**F82** · Where: ch11_02.tex:149–152 · Severity: suggestion · Pattern: F
Now:
```tex
Ausmultiplizieren der linken Seite und Sammeln
der Terme mit $\theta$ auf einer Seite ergibt
$\theta(k_\mathrm{des}+k_\mathrm{ads}p)=k_\mathrm{ads}p$. Division durch die Summe in der Klammer
ergibt
```
Proposed:
```tex
Wir multiplizieren die linke Seite aus und sammeln
die Terme mit $\theta$ auf einer Seite:
$\theta(k_\mathrm{des}+k_\mathrm{ads}p)=k_\mathrm{ads}p$. Teilen wir durch die Summe in der Klammer,
so folgt
```
Reason: "ergibt" three times in three clauses, each after a nominal subject.

**F83** · Where: ch11_02.tex:157 · Severity: suggestion · Pattern: B
Now:
```tex
die Langmuir-Konstante ist, in $\mathrm{bar^{-1}}$ (nicht
```
Proposed:
```tex
die Langmuir-Konstante in $\mathrm{bar^{-1}}$ ist (nicht
```
Reason: the unit trails after the verb.

**F84** · Where: ch11_02.tex:176 · Severity: suggestion · Pattern: B
Now:
```tex
$b={\val{s112-bn2-m}\times10^{\val{s112-bn2-e}}}\ \mathrm{bar^{-1}}$, etwa um den Faktor \val{s112-bratio} kleiner, und selbst
```
Proposed:
```tex
$b={\val{s112-bn2-m}\times10^{\val{s112-bn2-e}}}\ \mathrm{bar^{-1}}$ und damit etwa um den Faktor \val{s112-bratio} kleiner; selbst
```
Reason: adjective apposition after the value, then ", und" with a new statement.

**F85** · Where: ch11_02.tex:197–200 · Severity: should-fix · Pattern: E
Now:
```tex
Eine Reaktion eines
adsorbierten Moleküls, das auf seinem Platz zerfällt oder sich umlagert, läuft mit einer
Geschwindigkeit ab, die der Zahl solcher Moleküle auf der Oberfläche proportional ist, also
$\theta$.
```
Proposed:
```tex
Zerfällt ein
adsorbiertes Molekül auf seinem Platz oder lagert es sich um, so ist die Geschwindigkeit dieser
Reaktion der Zahl solcher Moleküle auf der Oberfläche proportional, also proportional zu
$\theta$.
```
Reason: "Eine Reaktion eines Moleküls, das" is a genitive chain; the final "also θ" has no grammatical place.

**F86** · Where: ch11_02.tex:209–210 · Severity: suggestion · Pattern: B
Now:
```tex
Die technische Ammoniaksynthese,
$\mathrm{N_2}+3\,\mathrm{H_2}\rightleftharpoons2\,\mathrm{NH_3}$, läuft
```
Proposed:
```tex
Die technische Ammoniaksynthese
($\mathrm{N_2}+3\,\mathrm{H_2}\rightleftharpoons2\,\mathrm{NH_3}$) läuft
```
Reason: comma apposition of an equation between subject and verb.

**F87** · Where: ch11_02.tex:216–218 · Severity: suggestion · Pattern: E
Now:
```tex
Die Reaktion wäre dann bei den Reaktortemperaturen aus
Abschnitt~\ref{sec-ch08-compositions}, bei denen $K$ noch eine brauchbare Ausbeute zulässt,
vernachlässigbar langsam.
```
Proposed:
```tex
Bei den Reaktortemperaturen aus
Abschnitt~\ref{sec-ch08-compositions}, bei denen $K$ noch eine brauchbare Ausbeute zulässt, wäre die
Reaktion dann vernachlässigbar langsam.
```
Reason: "wäre … vernachlässigbar langsam" brackets a relative clause; the known temperatures go first.

**F88** · Where: ch11_02.tex:227–228 · Severity: suggestion · Pattern: C
Now:
```tex
wie sie auch
aussehen, die Bruttogleichung
```
Proposed:
```tex
wie diese Mechanismen auch
aussehen, die Bruttogleichung
```
Reason: "sie" can point to "Einzelheiten", "Spektroskopie und Rechnungen" or "Mechanismen".

**F89** · Where: ch11_02.tex:232–233 · Severity: should-fix · Pattern: A
Now:
```tex
Ein \term{Enzym} ist ein biologischer Katalysator, fast immer ein Protein, und das Molekül, auf das
es wirkt, sein \term{Substrat}, bindet an eine Tasche des Enzyms, die \term{aktives Zentrum} heißt.
```
Proposed:
```tex
Ein \term{Enzym} ist ein biologischer Katalysator, fast immer ein Protein. Das Molekül, auf das
es wirkt, ist sein \term{Substrat}. Das Substrat bindet an eine Tasche des Enzyms, die \term{aktives Zentrum} heißt.
```
Reason: three definitions in one sentence, two of them as appositions; the verb "bindet" comes after 20 words.

**F90** · Where: ch11_02.tex:254–255 · Severity: should-fix · Pattern: B
Now:
```tex
wobei $[\mathrm{E}]_0$ die Gesamtkonzentration des Enzyms ist, frei und gebunden, die während einer
Messung konstant bleibt (Herleitung~\ref{der-ch11-cat-mm}).
```
Proposed:
```tex
wobei $[\mathrm{E}]_0$ die Gesamtkonzentration des freien und gebundenen Enzyms ist; sie bleibt während einer
Messung konstant (Herleitung~\ref{der-ch11-cat-mm}).
```
Reason: "frei und gebunden" trails after the verb and separates "Gesamtkonzentration" from its relative "die".

**F91** · Where: ch11_02.tex:260–263 · Severity: should-fix · Pattern: B
Now:
```tex
$(k_\mathrm{cat}/K_\mathrm{M})[\mathrm{E}]_0[\mathrm{S}]$, insgesamt zweiter Ordnung und erster Ordnung bezüglich des Substrats. Für $[\mathrm{S}]\gg K_\mathrm{M}$ ist sie gleich $k_\mathrm{cat}[\mathrm{E}]_0$,
nullter Ordnung bezüglich des Substrats, und $k_\mathrm{cat}$ ist die \term{Wechselzahl} (engl.
\engl{\textit{turnover number}}), die Zahl der Substratmoleküle, die ein Enzymmolekül im gesättigten
Zustand pro Sekunde umsetzt.
```
Proposed:
```tex
$(k_\mathrm{cat}/K_\mathrm{M})[\mathrm{E}]_0[\mathrm{S}]$ und damit insgesamt zweiter Ordnung und erster Ordnung bezüglich des Substrats. Für $[\mathrm{S}]\gg K_\mathrm{M}$ ist sie gleich $k_\mathrm{cat}[\mathrm{E}]_0$
und damit nullter Ordnung bezüglich des Substrats. Die Konstante $k_\mathrm{cat}$ ist die \term{Wechselzahl} (engl.
\engl{\textit{turnover number}}): die Zahl der Substratmoleküle, die ein Enzymmolekül im gesättigten
Zustand pro Sekunde umsetzt.
```
Reason: verbless order fragments after each formula, and the definition of the Wechselzahl chained with ", und".

**F92** · Where: ch11_02.tex:269–270 · Severity: suggestion · Pattern: B
Now:
```tex
sondern die Konzentration der halben Sättigung, größer als
die Dissoziationskonstante, weil auch der Produktschritt ES abbaut.
```
Proposed:
```tex
sondern die Konzentration der halben Sättigung. Dabei ist $K_\mathrm{M}$ größer als
die Dissoziationskonstante, weil auch der Produktschritt ES abbaut.
```
Reason: trailing adjective apposition with its own "weil" clause.

**F93** · Where: ch11_02.tex:293–294 · Severity: suggestion · Pattern: B
Now:
```tex
Als Nächstes brauchen wir das freie Enzym, den Teil der Gesamtmenge, der nicht gebunden ist,
$[\mathrm{E}]=[\mathrm{E}]_0-[\mathrm{ES}]$.
```
Proposed:
```tex
Als Nächstes brauchen wir das freie Enzym, also den Teil der Gesamtmenge, der nicht gebunden ist:
$[\mathrm{E}]=[\mathrm{E}]_0-[\mathrm{ES}]$.
```
Reason: apposition and formula both trail; the colon marks the formula as the answer.

**F94** · Where: ch11_02.tex:295–297 · Severity: suggestion · Pattern: G
Now:
```tex
Ausmultiplizieren der linken
Seite, Verschieben des Terms $[\mathrm{ES}][\mathrm{S}]$ auf die rechte Seite und Ausklammern von
$[\mathrm{ES}]$ ergibt
```
Proposed:
```tex
Wir multiplizieren die linke
Seite aus, bringen den Term $[\mathrm{ES}][\mathrm{S}]$ auf die rechte Seite, klammern
$[\mathrm{ES}]$ aus und erhalten
```
Reason: three nominalized operations as one subject.

**F95** · Where: ch11_02.tex:311 · Severity: suggestion · Pattern: B
Now:
```tex
von $k_\mathrm{cat}[\mathrm{E}]_0$, $\mathrm{mol\,L^{-1}\,s^{-1}}$.
```
Proposed:
```tex
$\mathrm{mol\,L^{-1}\,s^{-1}}$ von $k_\mathrm{cat}[\mathrm{E}]_0$.
```
Reason: the unit trails as an apposition after the formula; two formulas in a row with a comma.

**F96** · Where: ch11_02.tex:316–317 · Severity: suggestion · Pattern: B
Now:
```tex
Ihre Einheit,
$\mathrm{L\,mol^{-1}\,s^{-1}}$, erlaubt
```
Proposed:
```tex
Ihre Einheit
$\mathrm{L\,mol^{-1}\,s^{-1}}$ erlaubt
```
Reason: §3c: the unit names "Ihre Einheit".

**F97** · Where: ch11_02.tex:320–321 · Severity: should-fix · Pattern: B
Now:
```tex
Invertase spaltet Saccharose, also die Reaktion, zu der $\dechelfkunkat$ gehört; ihre Wechselzahl,
$k_\mathrm{cat}={\val{s112-inv-kcat-m}\times10^{\val{s112-inv-kcat-e}}}\ \mathrm{s^{-1}}$, lässt sich
```
Proposed:
```tex
Invertase spaltet Saccharose und katalysiert damit die Reaktion, zu der $\dechelfkunkat$ gehört; ihre Wechselzahl
$k_\mathrm{cat}={\val{s112-inv-kcat-m}\times10^{\val{s112-inv-kcat-e}}}\ \mathrm{s^{-1}}$ lässt sich
```
Reason: "Saccharose, also die Reaktion" equates a substance with a reaction (English apposition).

**F98** · Where: ch11_02.tex:322–326 · Severity: should-fix · Pattern: C
Now:
```tex
Das Verhältnis
$k_\mathrm{cat}/\dechelfkunkat={\val{s112-inv-enh-m}\times10^{\val{s112-inv-enh-e}}}$ entspricht,
nach demselben Argument wie bei der Säure, einem um
$RT\ln(k_\mathrm{cat}/\dechelfkunkat)=\SI{\val{s112-inv-dG}}{\kilo\joule\per\mole}$ niedrigeren Pass
bei \SI{\val{s112-T25}}{\kelvin}.
```
Proposed:
```tex
Nach demselben Argument wie bei der Säure entspricht das Verhältnis
$k_\mathrm{cat}/\dechelfkunkat={\val{s112-inv-enh-m}\times10^{\val{s112-inv-enh-e}}}$ einem Pass, der
bei \SI{\val{s112-T25}}{\kelvin} um
$RT\ln(k_\mathrm{cat}/\dechelfkunkat)=\SI{\val{s112-inv-dG}}{\kilo\joule\per\mole}$ niedriger liegt.
```
Reason: an equation with a value inside a prenominal adjective ("einem um … niedrigeren Pass").

**F99** · Where: ch11_02.tex:329–335 · Severity: should-fix · Pattern: B
Now:
```tex
Spezifitätskonstante,
$k_\mathrm{cat}/K_\mathrm{M}$
${}={\val{s112-inv-spec-m}\times10^{\val{s112-inv-spec-e}}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$,
geteilt durch $\dechelfkunkat$ ergibt
${\val{s112-inv-prof-m}\times10^{\val{s112-inv-prof-e}}}\ \mathrm{L\,mol^{-1}}$, die
\term{katalytische Leistungsfähigkeit} des Enzyms (engl. \engl{\textit{catalytic proficiency}}),
ein Verhältnis mit der Einheit einer Assoziationskonstante.
```
Proposed:
```tex
Spezifitätskonstante
$k_\mathrm{cat}/K_\mathrm{M}$
${}={\val{s112-inv-spec-m}\times10^{\val{s112-inv-spec-e}}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$,
geteilt durch $\dechelfkunkat$, ergibt
${\val{s112-inv-prof-m}\times10^{\val{s112-inv-prof-e}}}\ \mathrm{L\,mol^{-1}}$. Dieses Verhältnis mit der
Einheit einer Assoziationskonstante ist die
\term{katalytische Leistungsfähigkeit} des Enzyms (engl. \engl{\textit{catalytic proficiency}}).
```
Reason: the new term arrives as the first of two trailing appositions after the value.

**F100** · Where: ch11_02.tex:344–345 · Severity: suggestion · Pattern: B
Now:
```tex
ist der Kehrwert der katalytischen Leistungsfähigkeit, etwa
${\val{s112-inv-kts-m}\times10^{\val{s112-inv-kts-e}}}\ \mathrm{mol\,L^{-1}}$, nur ein formaler
```
Proposed:
```tex
ist der Kehrwert der katalytischen Leistungsfähigkeit (etwa
${\val{s112-inv-kts-m}\times10^{\val{s112-inv-kts-e}}}\ \mathrm{mol\,L^{-1}}$) nur ein formaler
```
Reason: comma apposition of a value between subject and predicate.

**F101** · Where: ch11_02.tex:356–357 · Severity: suggestion · Pattern: B
Now:
```tex
Enzymmolekül bei einer Kohlenstoffdioxidkonzentration von
\SI{\val{s112-ca-S}}{\milli\mole\per\litre}, zur Veranschaulichung gewählt, und vergleichen Sie die
```
Proposed:
```tex
Enzymmolekül bei einer zur Veranschaulichung gewählten Kohlenstoffdioxidkonzentration von
\SI{\val{s112-ca-S}}{\milli\mole\per\litre}, und vergleichen Sie die
```
Reason: the trailing participle "zur Veranschaulichung gewählt" is an English afterthought (Chapter 10, F60).

**F102** · Where: ch11_02.tex:384 · Severity: suggestion · Pattern: B
Now:
```tex
$k_\mathrm{cat}/K_\mathrm{M}=k_1k_\mathrm{cat}/(k_{-1}+k_\mathrm{cat})$, kleiner als $k_1$, weil der
```
Proposed:
```tex
$k_\mathrm{cat}/K_\mathrm{M}=k_1k_\mathrm{cat}/(k_{-1}+k_\mathrm{cat})$; das ist kleiner als $k_1$, weil der
```
Reason: verbless comparative tail after a formula.

**F103** · Where: ch11_02.tex:391–392 · Severity: should-fix · Pattern: C
Now:
```tex
\step{Jetzt Sie} Berechnen Sie die Spezifitätskonstante der Trehalase aus Honigbienen, die den
Zucker Trehalose spaltet, aus
```
Proposed:
```tex
\step{Jetzt Sie} Die Trehalase aus Honigbienen spaltet den Zucker Trehalose. Berechnen Sie die
Spezifitätskonstante dieses Enzyms aus
```
Reason: "die" can point to "Honigbienen" or "Trehalase" until the singular verb arrives.

**F104** · Where: ch11_02.tex:406–410 · Severity: should-fix · Pattern: E
Now:
```tex
Seine Geschwindigkeiten wurden aus
den Konstanten der Invertase mit $[\mathrm{E}]_0=\SI{\val{s112-sim-E0}}{\nano\mole\per\litre}$
berechnet, was $k_\mathrm{cat}[\mathrm{E}]_0=\SI{\val{s112-sim-vmax}}{\micro\mole\per\litre\per\second}$
ergibt, bei \val{s112-sim-nw} Saccharosekonzentrationen von \val{s112-sim-Slo} bis
\SI{\val{s112-sim-Shi}}{\milli\mole\per\litre}.
```
Proposed:
```tex
Seine Geschwindigkeiten wurden für
\val{s112-sim-nw} Saccharosekonzentrationen von \val{s112-sim-Slo} bis
\SI{\val{s112-sim-Shi}}{\milli\mole\per\litre} aus den Konstanten der Invertase berechnet, mit
$[\mathrm{E}]_0=\SI{\val{s112-sim-E0}}{\nano\mole\per\litre}$ und damit
$k_\mathrm{cat}[\mathrm{E}]_0=\SI{\val{s112-sim-vmax}}{\micro\mole\per\litre\per\second}$.
```
Reason: "bei … Saccharosekonzentrationen" trails after a "was … ergibt" clause it does not belong to.

**F105** · Where: ch11_02.tex:479–481 · Severity: should-fix · Pattern: E
Now:
```tex
\SI{\val{s112-mc-sdlb}}{\milli\mole\per\litre} bei der ungewichteten Geraden, die das wahre
$K_\mathrm{M}$ in \val{s112-mc-out-lb}\,\% der Läufe um mehr als \val{s112-mc-thr}\,\% verfehlt,
gegenüber \val{s112-mc-out-nl}\,\% bei der nichtlinearen Anpassung.
```
Proposed:
```tex
\SI{\val{s112-mc-sdlb}}{\milli\mole\per\litre} bei der ungewichteten Geraden. Die ungewichtete Gerade
verfehlt das wahre $K_\mathrm{M}$ in \val{s112-mc-out-lb}\,\% der Läufe um mehr als
\val{s112-mc-thr}\,\%, die nichtlineare Anpassung in \val{s112-mc-out-nl}\,\%.
```
Reason: the second result sits in a relative clause with a "gegenüber" tail; four percentages in one clause.

**F106** · Where: ch11_02.tex:481–484 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Gerade durch dieselben
Kehrwerte, aber mit jedem Punkt nach seiner eigenen Unsicherheit gewichtet, schneidet ebenso gut ab
wie die nichtlineare Anpassung, mit einer Standardabweichung von
\SI{\val{s112-mc-sdwl}}{\milli\mole\per\litre}, und sie verfehlt das wahre $K_\mathrm{M}$ in
```
Proposed:
```tex
Gewichten wir dagegen jeden Punkt einer Geraden durch dieselben
Kehrwerte nach seiner eigenen Unsicherheit, so schneidet die Gerade ebenso gut ab
wie die nichtlineare Anpassung: Die Standardabweichung beträgt dann
\SI{\val{s112-mc-sdwl}}{\milli\mole\per\litre}, und die Gerade verfehlt das wahre $K_\mathrm{M}$ in
```
Reason: a participle insertion between subject and verb, a "mit"-tail, and "sie" that can point to "Anpassung".

**F107** · Where: ch11_02.tex:494–497 · Severity: should-fix · Pattern: B
Now:
```tex
Der Inhibitor I bindet in einem schnellen Gleichgewicht,
$\mathrm{E}+\mathrm{I}\rightleftharpoons\mathrm{EI}$, das durch die
\term{Inhibitorkonstante} $K_\mathrm{i}=[\mathrm{E}][\mathrm{I}]/[\mathrm{EI}]$ gekennzeichnet ist, die
Dissoziationskonstante von EI.
```
Proposed:
```tex
Der Inhibitor I bindet in einem schnellen Gleichgewicht
($\mathrm{E}+\mathrm{I}\rightleftharpoons\mathrm{EI}$), das durch die
\term{Inhibitorkonstante} $K_\mathrm{i}=[\mathrm{E}][\mathrm{I}]/[\mathrm{EI}]$ gekennzeichnet ist. Sie ist die
Dissoziationskonstante von EI.
```
Reason: the equation separates "Gleichgewicht" from its relative "das", and the meaning of K_i trails after the verb.

**F108** · Where: ch11_02.tex:499–501 · Severity: should-fix · Pattern: C
Now:
```tex
Mit ihr
ergibt die Quasistationarität von ES eine Geschwindigkeit, die \ref{chl-ch11-cat-inhib} am Ende des
Kapitels herleitet,
```
Proposed:
```tex
Mit dieser Massenbilanz
ergibt die Quasistationarität von ES eine Geschwindigkeit, die in \ref{chl-ch11-cat-inhib} am Ende des
Kapitels hergeleitet wird,
```
Reason: "ihr" points two sentences back; "die V11.x herleitet" can be read with "die" as subject (OS's rule).

**F109** · Where: ch11_02.tex:518 · Severity: suggestion · Pattern: B
Now:
```tex
Wirkstoffkonzentration von \SI{\val{s112-I}}{\micro\mole\per\litre}, zur Veranschaulichung gewählt,
```
Proposed:
```tex
zur Veranschaulichung gewählten Wirkstoffkonzentration von \SI{\val{s112-I}}{\micro\mole\per\litre}
```
Reason: as F101.

**F110** · Where: ch11_02.tex:524–526 · Severity: suggestion · Pattern: A
Now:
```tex
Sulfamethoxazol ist tatsächlich selbst ein Substrat dieses Enzyms, mit
$k_\mathrm{cat}=\SI{\val{s112-ec-kcatsmx}}{\per\second}$ und
$K_\mathrm{M}=\SI{\val{s112-ec-KMsmx}}{\micro\mole\per\litre}$, und ein zweites Substrat
```
Proposed:
```tex
Sulfamethoxazol ist tatsächlich selbst ein Substrat dieses Enzyms
($k_\mathrm{cat}=\SI{\val{s112-ec-kcatsmx}}{\per\second}$,
$K_\mathrm{M}=\SI{\val{s112-ec-KMsmx}}{\micro\mole\per\litre}$). Ein zweites Substrat
```
Reason: a "mit"-tail of values, then ", und" with a general statement.

### ch11_02.tex, Aus der Praxis

**F111** · Where: ch11_02.tex:545–548 · Severity: should-fix · Pattern: B
Now:
```tex
Mit
\SI{\val{s112-pABA}}{\micro\mole\per\litre} pABA, einer zur Veranschaulichung gewählten
Konzentration, beträgt die Geschwindigkeit pro Molekül des Enzyms aus \emph{E.~coli},
$k_\mathrm{cat}[\mathrm{S}]/(K_\mathrm{M}+[\mathrm{S}])$, den Wert \SI{\val{s112-ec-v0}}{\per\second}.
```
Proposed:
```tex
Bei
einer zur Veranschaulichung gewählten pABA-Konzentration von \SI{\val{s112-pABA}}{\micro\mole\per\litre}
beträgt die Geschwindigkeit $k_\mathrm{cat}[\mathrm{S}]/(K_\mathrm{M}+[\mathrm{S}])$ pro Molekül des
Enzyms aus \emph{E.~coli} den Wert \SI{\val{s112-ec-v0}}{\per\second}.
```
Reason: two appositions (one of them a formula) between "beträgt die Geschwindigkeit" and its value.

**F112** · Where: ch11_02.tex:551 · Severity: suggestion · Pattern: B
Now:
```tex
$(K_\mathrm{M,app}+[\mathrm{S}])/(K_\mathrm{M}+[\mathrm{S}])$, eine Verlangsamung um den
```
Proposed:
```tex
$(K_\mathrm{M,app}+[\mathrm{S}])/(K_\mathrm{M}+[\mathrm{S}])$; das ist eine Verlangsamung um den
```
Reason: trailing nominative apposition.

**F113** · Where: ch11_02.tex:558–560 · Severity: suggestion · Pattern: B
Now:
```tex
Der Wirkstoff bindet an sie jedoch nur schwach,
mit $K_\mathrm{i}$ von \val{s112-s3-Ki} bis \SI{\val{s112-s1-Ki}}{\micro\mole\per\litre}, also dem
\val{s112-r-s3}-Fachen des DHPS-Werts für Sul3 und dem \val{s112-r-s1}-Fachen für Sul1.
```
Proposed:
```tex
Der Wirkstoff bindet an sie jedoch nur schwach:
$K_\mathrm{i}$ reicht von \val{s112-s3-Ki} bis \SI{\val{s112-s1-Ki}}{\micro\mole\per\litre}, also vom
\val{s112-r-s3}-Fachen des DHPS-Werts für Sul3 bis zum \val{s112-r-s1}-Fachen für Sul1.
```
Reason: a "mit"-tail and a dative apposition carry the numbers after the statement.

### ch11_02_practice.tex

**F114** · Where: ch11_02_practice.tex:4–6 · Severity: suggestion · Pattern: C
Now:
```tex
Invertzuckersirup, das Gemisch aus Glucose und Fructose, das in der
Süßwarenherstellung verwendet wird, lässt sich durch Erhitzen einer Saccharoselösung mit Säure
gewinnen.
```
Proposed:
```tex
In der Süßwarenherstellung verwendet man Invertzuckersirup, das Gemisch aus Glucose und
Fructose. Er lässt sich durch Erhitzen einer Saccharoselösung mit Säure
gewinnen.
```
Reason: apposition and relative clause between subject and verb.

**F115** · Where: ch11_02_practice.tex:6–8 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Wie groß ist bei \SI{\val{s112-c30}}{\degreeCelsius}, wo
$k_\mathrm{H^+}={\val{s112-kH30-m}\times10^{\val{s112-kH30-e}}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$ ist,
die Halbwertszeit
```
Proposed:
```tex
(a) Bei \SI{\val{s112-c30}}{\degreeCelsius} ist
$k_\mathrm{H^+}={\val{s112-kH30-m}\times10^{\val{s112-kH30-e}}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$. Wie groß ist dort
die Halbwertszeit
```
Reason: the given value sits in a "wo" clause inside the question.

**F116** · Where: ch11_02_practice.tex:38–41 · Severity: suggestion · Pattern: A
Now:
```tex
Berechnen
Sie den Beschleunigungsfaktor $k_\mathrm{cat}/\dechelfkunkat$ und die Absenkung der freien
Aktivierungsenthalpie bei \SI{\val{s112-T25}}{\kelvin}, wobei Sie beide Konstanten als nahe der
Raumtemperatur gültig annehmen, und vergleichen Sie die Absenkung mit der durch Invertase.}
```
Proposed:
```tex
Nehmen
Sie beide Konstanten als nahe der Raumtemperatur gültig an. Berechnen Sie den Beschleunigungsfaktor
$k_\mathrm{cat}/\dechelfkunkat$ und die Absenkung der freien Aktivierungsenthalpie bei
\SI{\val{s112-T25}}{\kelvin}, und vergleichen Sie die Absenkung mit der durch Invertase.}
```
Reason: the assumption sits in a "wobei" clause between two tasks.

**F117** · Where: ch11_02_practice.tex:44–46 · Severity: suggestion · Pattern: E
Now:
```tex
Anfangsgeschwindigkeiten wurden aus seinen veröffentlichten Konstanten bei
\SI{\val{s112-dh-c}}{\degreeCelsius} berechnet, nicht gemessen, mit einer zur Veranschaulichung
gewählten Enzymkonzentration von \SI{\val{s112-p5-E0}}{\nano\mole\per\litre}.
```
Proposed:
```tex
Anfangsgeschwindigkeiten sind nicht gemessen, sondern mit einer zur Veranschaulichung gewählten
Enzymkonzentration von \SI{\val{s112-p5-E0}}{\nano\mole\per\litre} aus seinen veröffentlichten
Konstanten bei \SI{\val{s112-dh-c}}{\degreeCelsius} berechnet.
```
Reason: ", nicht gemessen, mit …" are two English afterthoughts after the verb.

**F118** · Where: ch11_02_practice.tex:52–53 · Severity: suggestion · Pattern: E
Now:
```tex
(b) Wenn jede Geschwindigkeit
um denselben Prozentsatz unsicher wäre, welcher Punkt hätte
```
Proposed:
```tex
(b) Angenommen, jede Geschwindigkeit
wäre um denselben Prozentsatz unsicher: Welcher Punkt hätte
```
Reason: "Wenn …, welcher Punkt hätte" is English question order; German needs the inversion after a "wenn" clause.

**F119** · Where: ch11_02_practice.tex:59–60 · Severity: should-fix · Pattern: E
Now:
```tex
Berechnen Sie für beide
$K_\mathrm{M,app}$ bei
```
Proposed:
```tex
Berechnen Sie für beide Enzyme
$K_\mathrm{M,app}$ bei
```
Reason: "für beide K_M,app" reads as "both K_M,app"; the noun "beide" refers to is missing.

**F120** · Where: ch11_02_practice.tex:71 · Severity: suggestion · Pattern: B
Now:
```tex
vielen Metallen adsorbieren, $\mathrm{H_2}+2\,\text{Plätze}\rightleftharpoons2\,\mathrm{H(ads)}$.
```
Proposed:
```tex
vielen Metallen adsorbieren ($\mathrm{H_2}+2\,\text{Plätze}\rightleftharpoons2\,\mathrm{H(ads)}$).
```
Reason: equation apposition after the verb.

**F121** · Where: ch11_02_practice.tex:76 · Severity: should-fix · Pattern: E
Now:
```tex
Bedeckungsgrade von Gl.~\ref{eq-ch11-cat-langmuir} unterscheiden?
```
Proposed:
```tex
Bedeckungsgrade von der Langmuir-Isotherme (Gl.~\ref{eq-ch11-cat-langmuir}) unterscheiden?
```
Reason: "Bedeckungsgrade von Gl. 11.x" first reads as coverages taken from the equation.

**F122** · Where: ch11_02_practice.tex:82 · Severity: suggestion · Pattern: B
Now:
```tex
mit der diffusionskontrollierten Obergrenze,
```
Proposed:
```tex
mit der diffusionskontrollierten Obergrenze von
```
Reason: the value of the noun trails as a comma apposition.

### ch11_02_solutions.tex

**F123** · Where: ch11_02_solutions.tex:8–9 · Severity: suggestion · Pattern: B
Now:
```tex
\mathrm{s}$, oder
\SI{\val{s112-p1-th}}{\hour}, das Zehnfache der Halbwertszeit bei pH~\val{s112-pH1}.
```
Proposed:
```tex
\mathrm{s}$ oder
\SI{\val{s112-p1-th}}{\hour}; das ist das Zehnfache der Halbwertszeit bei pH~\val{s112-pH1}.
```
Reason: trailing apposition after a value.

**F124** · Where: ch11_02_solutions.tex:54–55 · Severity: suggestion · Pattern: E
Now:
```tex
${}=\SI{\val{s112-tre-dG}}{\kilo\joule\per\mole}$, gegenüber
\SI{\val{s112-inv-dG}}{\kilo\joule\per\mole} bei der Invertase.
```
Proposed:
```tex
${}=\SI{\val{s112-tre-dG}}{\kilo\joule\per\mole}$; bei der Invertase sind es
\SI{\val{s112-inv-dG}}{\kilo\joule\per\mole}.
```
Reason: "gegenüber"-tail with two values in a row.

**F125** · Where: ch11_02_solutions.tex:64 · Severity: should-fix · Pattern: C
Now:
```tex
auf einer Geraden, und ihre beiden Endpunkte legen sie fest.
```
Proposed:
```tex
auf einer Geraden; der erste und der letzte Punkt legen diese Gerade fest.
```
Reason: "ihre" and "sie" can each point to "Punkte", "Gerade" or "Rundung".

**F126** · Where: ch11_02_solutions.tex:80–82 · Severity: should-fix · Pattern: B
Now:
```tex
bei der niedrigsten Konzentration, \SI{\val{s112-p5-S1}}{\micro\mole\per\litre}, trägt daher den
längsten, einen $\val{s112-p5-q1}/\val{s112-p5-q5}=\val{s112-p5-bar}$-mal so langen wie den des Punkts bei
\SI{\val{s112-p5-S5}}{\micro\mole\per\litre}. Er liegt außerdem
```
Proposed:
```tex
bei der niedrigsten Konzentration (\SI{\val{s112-p5-S1}}{\micro\mole\per\litre}) trägt daher den
längsten. Dieser Fehlerbalken ist $\val{s112-p5-q1}/\val{s112-p5-q5}=\val{s112-p5-bar}$-mal so lang wie der des Punkts bei
\SI{\val{s112-p5-S5}}{\micro\mole\per\litre}. Der Punkt liegt außerdem
```
Reason: an elliptic accusative apposition ("den längsten, einen …-mal so langen wie den …"); after the split "Er"
would point to "Fehlerbalken", so the noun is named.

**F127** · Where: ch11_02_solutions.tex:87 · Severity: suggestion · Pattern: B
Now:
```tex
$K_\mathrm{M,app}=\SI{\val{s112-s1-KMapp}}{\micro\mole\per\litre}$, kaum über $K_\mathrm{M}$.
```
Proposed:
```tex
$K_\mathrm{M,app}=\SI{\val{s112-s1-KMapp}}{\micro\mole\per\litre}$ und damit kaum mehr als $K_\mathrm{M}$.
```
Reason: verbless comparative tail.

**F128** · Where: ch11_02_solutions.tex:94 · Severity: suggestion · Pattern: B
Now:
```tex
gebunden, $[\mathrm{E}]_0=[\mathrm{E}]+[\mathrm{ES}]+[\mathrm{EI}]$, und das Gleichgewicht ergibt
```
Proposed:
```tex
gebunden: $[\mathrm{E}]_0=[\mathrm{E}]+[\mathrm{ES}]+[\mathrm{EI}]$. Das Gleichgewicht ergibt
```
Reason: the mass balance stands as an apposition inside an ", und" chain.

**F129** · Where: ch11_02_solutions.tex:119–120 · Severity: suggestion · Pattern: D
Now:
```tex
und dort ist
es $1/\theta$ gegen $1/p$, das eine Gerade ergibt.}
```
Proposed:
```tex
und dort ergibt
$1/\theta$ gegen $1/p$ aufgetragen eine Gerade.}
```
Reason: the cleft "ist es …, das" renders "it is 1/θ against 1/p that".

### ch11_03.tex

**F130** · Where: ch11_03.tex:5–7 · Severity: suggestion · Pattern: E
Now:
```tex
\keyidea{Die Konzentrationen von Zwischenprodukten können oszillieren, während die Gesamtreaktion in
der freien Enthalpie bergab läuft, wenn fern vom Gleichgewicht ein autokatalytischer Schritt und eine
verzögerte negative Rückkopplung zusammenwirken.}
```
Proposed:
```tex
\keyidea{Wirken fern vom Gleichgewicht ein autokatalytischer Schritt und eine verzögerte negative
Rückkopplung zusammen, so können die Konzentrationen von Zwischenprodukten oszillieren, während die
Gesamtreaktion in der freien Enthalpie bergab läuft.}
```
Reason: the condition comes last, after a "während" clause it does not belong to.

**F131** · Where: ch11_03.tex:12 · Severity: suggestion · Pattern: C
Now:
```tex
und nur einige Zwischenprodukte, in winzigen Mengen vorhanden, steigen und fallen.
```
Proposed:
```tex
und nur einige Zwischenprodukte, die in winzigen Mengen vorhanden sind, steigen und fallen.
```
Reason: the participle insertion reads as an English reduced relative.

**F132** · Where: ch11_03.tex:15 · Severity: suggestion · Pattern: A
Now:
```tex
zeigen, was ein guter chemischer Oszillator braucht, und der Mechanismus der
```
Proposed:
```tex
zeigen, was ein guter chemischer Oszillator braucht. Der Mechanismus der
```
Reason: two "zeigen … zeigt" statements chained with ", und".

**F133** · Where: ch11_03.tex:28 · Severity: suggestion · Pattern: A
Now:
```tex
sondern die Konzentration einiger Zwischenprodukte, und der zweite Hauptsatz schränkt das $G$ des
```
Proposed:
```tex
sondern die Konzentration einiger Zwischenprodukte. Der zweite Hauptsatz schränkt das $G$ des
```
Reason: the conclusion of the paragraph is chained to a "nicht …, sondern" sentence.

**F134** · Where: ch11_03.tex:46 · Severity: suggestion · Pattern: A
Now:
```tex
das Gleichgewicht zudriftet, und klingt schließlich ab, weil sein $G$ weiter fällt,
```
Proposed:
```tex
das Gleichgewicht zudriftet. Schließlich klingt er ab, weil sein $G$ weiter fällt,
```
Reason: a 45-word sentence with "während", ", und", "weil", "bis" and "wo".

**F135** · Where: ch11_03.tex:85–86 · Severity: suggestion · Pattern: E
Now:
```tex
ist die Geschwindigkeitsgleichung $\mathrm{d}[\mathrm{X}]/\mathrm{d}t=k[\mathrm{A}][\mathrm{X}]$
der Zerfall erster Ordnung aus Abschnitt~\ref{sec-ch10-time} mit umgekehrtem Vorzeichen der rechten
```
Proposed:
```tex
entspricht die Geschwindigkeitsgleichung $\mathrm{d}[\mathrm{X}]/\mathrm{d}t=k[\mathrm{A}][\mathrm{X}]$
dem Zerfall erster Ordnung aus Abschnitt~\ref{sec-ch10-time}, nur mit umgekehrtem Vorzeichen der rechten
```
Reason: "ist [Gleichung] der Zerfall" puts formula and predicate noun side by side.

**F136** · Where: ch11_03.tex:100–101 · Severity: suggestion · Pattern: B
Now:
```tex
einen Vorgang, der den Autokatalysator entfernt oder seine Bildung blockiert, und die negative
Rückkopplung muss verzögert wirken.
```
Proposed:
```tex
also einen Vorgang, der den Autokatalysator entfernt oder seine Bildung blockiert. Diese negative
Rückkopplung muss verzögert wirken.
```
Reason: definitional apposition, then the key condition chained with ", und".

**F137** · Where: ch11_03.tex:110 · Severity: suggestion · Pattern: B
Now:
```tex
die bromige Säure, $\mathrm{HBrO_2}$,
```
Proposed:
```tex
die bromige Säure $\mathrm{HBrO_2}$,
```
Reason: §3c: the formula names the acid and needs no commas.

**F138** · Where: ch11_03.tex:158–159 · Severity: suggestion · Pattern: A
Now:
```tex
Ein Punkt, der sich nicht bewegt, ist ein stationärer Zustand, eine Kurve, die sich schließt, ist ein
Zyklus, der sich ohne Ende wiederholt, und eine spiralförmige Kurve
```
Proposed:
```tex
Ein Punkt, der sich nicht bewegt, ist ein stationärer Zustand; eine Kurve, die sich schließt, ist ein
Zyklus, der sich ohne Ende wiederholt; eine spiralförmige Kurve
```
Reason: three definitions separated only by commas run together with their relative clauses.

**F139** · Where: ch11_03.tex:185 · Severity: suggestion · Pattern: C
Now:
```tex
Rand X, nicht mehr verbraucht, wieder anwächst und den Zustand nach rechts trägt.
```
Proposed:
```tex
Rand X, das nicht mehr verbraucht wird, wieder anwächst und den Zustand nach rechts trägt.
```
Reason: participle insertion ("X, nicht mehr verbraucht,") inside a "bis" clause. ("das" can only be X.)

**F140** · Where: ch11_03.tex:186–187 · Severity: suggestion · Pattern: E
Now:
```tex
daher gegen den Uhrzeigersinn durchlaufen, und $[\mathrm{Y}]$ erreicht sein Maximum oben auf der
Schleife, eine Vierteldrehung nachdem $[\mathrm{X}]$ an ihrem rechten Rand sein Maximum erreicht hat.
```
Proposed:
```tex
daher gegen den Uhrzeigersinn durchlaufen: $[\mathrm{X}]$ erreicht sein Maximum am rechten Rand der
Schleife, $[\mathrm{Y}]$ das seine eine Vierteldrehung später oben auf der Schleife.
```
Reason: the earlier event comes last in a trailing "nachdem" phrase; time order reads more easily.

**F141** · Where: ch11_03.tex:228–230 · Severity: should-fix · Pattern: B
Now:
```tex
Der autokatalytische Schritt macht aus zwei X drei,
einen Nettogewinn von einem X für jedes verbrauchte Y; seine Geschwindigkeit
$k_2[\mathrm{X}]^2[\mathrm{Y}]$ erscheint
```
Proposed:
```tex
Der autokatalytische Schritt macht aus zwei X drei;
das ist ein Nettogewinn von einem X für jedes verbrauchte Y. Die Geschwindigkeit
$k_2[\mathrm{X}]^2[\mathrm{Y}]$ dieses Schritts erscheint
```
Reason: accusative apposition after "drei"; "seine" can point to "Nettogewinn" or "Schritt".

**F142** · Where: ch11_03.tex:256 · Severity: suggestion · Pattern: B
Now:
```tex
$[\mathrm{X}]$ entfernen X, der erste, indem er es in Y umwandelt.
```
Proposed:
```tex
$[\mathrm{X}]$ entfernen X; der erste wandelt es dabei in Y um.
```
Reason: the elliptic tail "der erste, indem er" hangs on the main clause.

**F143** · Where: ch11_03.tex:274 · Severity: should-fix · Pattern: C
Now:
```tex
Potenz, und keine Formel löst sie.
```
Proposed:
```tex
Potenz. Keine Formel löst diese Gleichungen.
```
Reason: "sie" can point to "Geschwindigkeit" or to the equations of Gl. 11.x.

**F144** · Where: ch11_03.tex:282–283 · Severity: should-fix · Pattern: C
Now:
```tex
Konzentration um ihre Änderungsrate, ausgewertet mit den Werten am Anfang des Schritts,
mal $\Delta t$.
```
Proposed:
```tex
Konzentration um ihre Änderungsrate mal $\Delta t$; die Änderungsrate wird dabei mit den Werten am
Anfang des Schritts ausgewertet.
```
Reason: the participle insertion splits the product "Änderungsrate mal Δt"; "mal Δt" is left alone.

**F145** · Where: ch11_03.tex:336–337 · Severity: suggestion · Pattern: B
Now:
```tex
so ändert sich die Periode nur um \val{s113-per-half-pct}\,\%, auf
\val{s113-per-e2}, und das Maximum von $[\mathrm{X}]$ auf \val{s113-xmax-e2}.
```
Proposed:
```tex
so ändert sich die Periode nur um \val{s113-per-half-pct}\,\% (auf
\val{s113-per-e2}), und das Maximum von $[\mathrm{X}]$ verschiebt sich auf \val{s113-xmax-e2}.
```
Reason: value apposition, then a gapped "und das Maximum … auf" without a verb.

**F146** · Where: ch11_03.tex:344 · Severity: suggestion · Pattern: E
Now:
```tex
Der Schritt muss kurz sein gegenüber dem schnellsten Teil des Zyklus, hier der Spitze, und nicht
```
Proposed:
```tex
Der Schritt muss kurz gegenüber dem schnellsten Teil des Zyklus sein (hier der Spitze) und nicht
```
Reason: "muss kurz sein gegenüber" leaves the comparison outside the verbal bracket, as in English.

**F147** · Where: ch11_03.tex:360–361 · Severity: suggestion · Pattern: B
Now:
```tex
Punkte sind eine genaue Lösung, deren Periode von \val{s113-per-acc} um \val{s113-per-diff-pct}\,\%
  kürzer ist als die des Euler-Ergebnisses.
```
Proposed:
```tex
Punkte sind eine genaue Lösung; ihre Periode von \val{s113-per-acc} ist um \val{s113-per-diff-pct}\,\%
  kürzer als die des Euler-Ergebnisses.
```
Reason: "von X um Y %" puts two values in a row inside a relative clause.

**F148** · Where: ch11_03.tex:374–375 · Severity: should-fix · Pattern: C
Now:
```tex
hat, und ein
gestörtes Gemisch kehrt zu ihm zurück.
```
Proposed:
```tex
hat. Ein
gestörtes Gemisch kehrt zum Grenzzyklus zurück.
```
Reason: "zu ihm" can point to "Ort" (the start) as well as to the limit cycle, which inverts the meaning.

**F149** · Where: ch11_03.tex:381 · Severity: suggestion · Pattern: C
Now:
```tex
Rands fällt X, nicht mehr von Y gespeist, zurück,
```
Proposed:
```tex
Rands wird X nicht mehr von Y gespeist und fällt zurück,
```
Reason: participle insertion inside the separable verb "fällt … zurück".

**F150** · Where: ch11_03.tex:382–384 · Severity: should-fix · Pattern: B
Now:
```tex
Mechanismus der Belousov-Zhabotinsky-Reaktion weiter unten hat denselben zeitlichen Ablauf, eine
langsame Phase, in der Bromid verbraucht wird, gefolgt von einem schnellen autokatalytischen
Umschalten, obwohl dort Bromid die Autokatalyse blockiert, während Y sie im Brüsselator speist.
```
Proposed:
```tex
Mechanismus der Belousov-Zhabotinsky-Reaktion weiter unten hat denselben zeitlichen Ablauf: Auf eine
langsame Phase, in der Bromid verbraucht wird, folgt ein schnelles autokatalytisches
Umschalten. Dort blockiert allerdings Bromid die Autokatalyse, während Y sie im Brüsselator speist.
```
Reason: apposition, relative clause, "gefolgt von", "obwohl" and "während" in one 45-word sentence.

**F151** · Where: ch11_03.tex:390–391 · Severity: suggestion · Pattern: D
Now:
```tex
Ein typisches Rezept mischt Natriumbromat, etwas Natriumbromid und Malonsäure,
$\mathrm{CH_2(COOH)_2}$, in Schwefelsäure und gibt den Katalysator zuletzt hinzu.
```
Proposed:
```tex
Nach einem typischen Rezept mischt man Natriumbromat, etwas Natriumbromid und Malonsäure
($\mathrm{CH_2(COOH)_2}$) in Schwefelsäure und gibt den Katalysator zuletzt hinzu.
```
Reason: "Ein Rezept mischt" renders "A recipe mixes"; a German recipe does not act.

**F152** · Where: ch11_03.tex:398 · Severity: suggestion · Pattern: F
Now:
```tex
zeigen periodische Farbwechsel mit Perioden von
```
Proposed:
```tex
wechseln ihre Farbe mit Perioden von
```
Reason: "periodische … Perioden" repeats the stem.

**F153** · Where: ch11_03.tex:409–411 · Severity: should-fix · Pattern: B
Now:
```tex
Wir geben ihn in Grundzügen wieder, mit seinen anorganischen Schritten,
nummeriert von R1 bis R6, und der organischen Chemie in Worten zusammengefasst
(Tabelle~\ref{tab-ch11-osc-fkn}).
```
Proposed:
```tex
Wir geben ihn in Grundzügen wieder (Tabelle~\ref{tab-ch11-osc-fkn}): seine anorganischen Schritte,
nummeriert von R1 bis R6, und die organische Chemie, in Worten zusammengefasst.
```
Reason: the "mit"-tail coordinates a dative noun with a participle phrase ("und der organischen Chemie … zusammengefasst").

**F154** · Where: ch11_03.tex:411–414 · Severity: should-fix · Pattern: E
Now:
```tex
Abgesehen von ihrer
Disproportionierung (R4), deren Geschwindigkeit mit dem Quadrat ihrer Konzentration wächst und die
daher nur bei reichlich vorhandenem $\mathrm{HBrO_2}$ eine Rolle spielt, hat sie zwei mögliche
Schicksale.
```
Proposed:
```tex
Ihre
Disproportionierung (R4) läuft mit einer Geschwindigkeit, die mit dem Quadrat der
$\mathrm{HBrO_2}$-Konzentration wächst, und spielt daher nur bei reichlich vorhandenem
$\mathrm{HBrO_2}$ eine Rolle. Davon abgesehen hat diese Spezies zwei mögliche Schicksale.
```
Reason: a 30-word fronted phrase with two relative clauses before the verb "hat"; "diese Spezies" keeps the next
sentence's "Sie" tied to HBrO₂.

**F155** · Where: ch11_03.tex:448 · Severity: suggestion · Pattern: E
Now:
```tex
Zuerst, solange reichlich Bromid vorhanden ist, läuft Prozess A ab,
```
Proposed:
```tex
Solange reichlich Bromid vorhanden ist, läuft zuerst Prozess A ab,
```
Reason: "Zuerst, solange …, läuft" puts a comma insertion in the first position (English order).

**F156** · Where: ch11_03.tex:455–456 · Severity: suggestion · Pattern: B
Now:
```tex
Jedes Radikal oxidiert Ce(III) zu Ce(IV), oder
in einem Ferroin-Rezept Ferroin zu Ferriin, und wird dabei
```
Proposed:
```tex
Jedes Radikal oxidiert Ce(III) zu Ce(IV)
(in einem Ferroin-Rezept Ferroin zu Ferriin) und wird dabei
```
Reason: the comma insertion makes ", und wird dabei" look like a third alternative.

**F157** · Where: ch11_03.tex:478–479 · Severity: suggestion · Pattern: B
Now:
```tex
für R5, beide mit
$\mathrm{H^+}$ als Reaktant geschrieben.
```
Proposed:
```tex
für R5; beide sind mit
$\mathrm{H^+}$ als Reaktant geschrieben.
```
Reason: trailing participle phrase without a verb.

**F158** · Where: ch11_03.tex:480–481 · Severity: suggestion · Pattern: B
Now:
```tex
und vergleichen Sie sie mit dem zu Beginn zugegebenen Bromid,
\SI{\val{s113-br}}{\milli\mole\per\litre}.
```
Proposed:
```tex
und vergleichen Sie sie mit dem zu Beginn zugegebenen Bromid
(\SI{\val{s113-br}}{\milli\mole\per\litre}).
```
Reason: trailing value apposition.

**F159** · Where: ch11_03.tex:483–485 · Severity: suggestion · Pattern: D
Now:
```tex
Es sind die an die kinetischen Daten
angepassten Geschwindigkeitsgesetze, nicht wie bei einem Elementarschritt aus den Gleichungen
abgelesene.
```
Proposed:
```tex
Diese Geschwindigkeitsgesetze sind an die kinetischen Daten
angepasst und nicht, wie bei einem Elementarschritt, aus den Gleichungen
abgelesen.
```
Reason: "Es sind die …, nicht … abgelesene" renders "They are the …, not … read"; the elliptic adjective dangles.

**F160** · Where: ch11_03.tex:507 · Severity: suggestion · Pattern: B
Now:
```tex
Das zu Beginn zugegebene Bromid, \SI{\val{s113-br}}{\milli\mole\per\litre}, ist etwa das
```
Proposed:
```tex
Das zu Beginn zugegebene Bromid (\SI{\val{s113-br}}{\milli\mole\per\litre}) ist etwa das
```
Reason: comma apposition of a value between subject and verb.

**F161** · Where: ch11_03.tex:522 · Severity: suggestion · Pattern: B
Now:
```tex
ein reduziertes Modell mit drei Variablen,
```
Proposed:
```tex
ein reduziertes Modell mit drei Variablen:
```
Reason: a second apposition inside the first; the colon announces the list.

**F162** · Where: ch11_03.tex:526 · Severity: should-fix · Pattern: C
Now:
```tex
Bromid ist der Inhibitor, der es entfernt, und der oxidierte
```
Proposed:
```tex
Bromid ist der Inhibitor, der $\mathrm{HBrO_2}$ entfernt, und der oxidierte
```
Reason: "es" can point to "Bromid", the subject of its own clause.

**F163** · Where: ch11_03.tex:528–529 · Severity: suggestion · Pattern: C
Now:
```tex
Er ist ein Modell des
Mechanismus, gebaut, um dessen Umschalten zu erfassen, und nicht der Mechanismus selbst.
```
Proposed:
```tex
Er bildet den
Mechanismus nach, um dessen Umschalten zu erfassen, und ist nicht der Mechanismus selbst.
```
Reason: a bare participle "gebaut" as an insertion; German uses the verb.

**F164** · Where: ch11_03.tex:541–543 · Severity: suggestion · Pattern: E
Now:
```tex
Zwei Fronten, die sich
treffen, löschen sich daher gegenseitig aus, statt einander zu durchdringen, anders als Wellen auf
dem Wasser.
```
Proposed:
```tex
Anders als Wellen auf dem Wasser löschen sich
zwei Fronten, die sich treffen, daher gegenseitig aus, statt einander zu durchdringen.
```
Reason: the comparison trails as an afterthought after the "statt" clause.

### ch11_03_practice.tex

**F165** · Where: ch11_03_practice.tex:6–7 · Severity: suggestion · Pattern: C
Now:
```tex
Gemisch, ständig durch einen gerührten Durchflussreaktor gepumpt, oszillieren kann, solange der
Zulauf anhält.
```
Proposed:
```tex
Gemisch oszillieren kann, solange der Zulauf anhält, wenn es ständig durch einen gerührten
Durchflussreaktor gepumpt wird.
```
Reason: participle insertion between subject and verb inside a "während" clause.

**F166** · Where: ch11_03_practice.tex:15 · Severity: suggestion · Pattern: B
Now:
```tex
Bromat, die doppelte Konzentration wie im Rezept von
```
Proposed:
```tex
Bromat, also doppelt so viel wie das Rezept von
```
Reason: trailing apposition; "die doppelte Konzentration wie" is not idiomatic.

**F167** · Where: ch11_03_practice.tex:20–21 · Severity: suggestion · Pattern: B
Now:
```tex
Um welchen Faktor muss das zu Beginn zugegebene Bromid,
\SI{\val{s113-br}}{\milli\mole\per\litre}, abnehmen,
```
Proposed:
```tex
Um welchen Faktor muss das zu Beginn zugegebene Bromid
(\SI{\val{s113-br}}{\milli\mole\per\litre}) abnehmen,
```
Reason: comma apposition of a value between subject and verb.

**F168** · Where: ch11_03_practice.tex:30–31 · Severity: suggestion · Pattern: E
Now:
```tex
(Rechentechnik) Führen Sie, ausgehend von
$[\mathrm{X}]_0=\val{s113-x0}$ und $[\mathrm{Y}]_0=\val{s113-y0}$, zwei Euler-Schritte von
```
Proposed:
```tex
(Rechentechnik) Beginnen Sie bei
$[\mathrm{X}]_0=\val{s113-x0}$ und $[\mathrm{Y}]_0=\val{s113-y0}$, und führen Sie zwei Euler-Schritte von
```
Reason: "Führen Sie … aus" brackets four lines with an insertion right after the verb.

**F169** · Where: ch11_03_practice.tex:35 · Severity: suggestion · Pattern: D
Now:
```tex
Vergleichen Sie die Fehler in $[\mathrm{X}]$ der beiden
```
Proposed:
```tex
Vergleichen Sie die Fehler in $[\mathrm{X}]$ bei den beiden
```
Reason: the genitive "der beiden Schrittweiten" attaches to $[\mathrm{X}]$.

**F170** · Where: ch11_03_practice.tex:38–41 · Severity: suggestion · Pattern: E
Now:
```tex
Entscheiden Sie für den Brüsselator in skalierten Einheiten,
ob das Gemisch oszilliert oder in seinem stationären Zustand zur Ruhe kommt, und geben Sie den
stationären Zustand an, für (a) $[\mathrm{A}]=\val{s113-pt-a1}$, $[\mathrm{B}]=\val{s113-pt-b1}$ und
(b) $[\mathrm{A}]=\val{s113-pt-a2}$, $[\mathrm{B}]=\val{s113-pt-b2}$.}
```
Proposed:
```tex
Entscheiden Sie für den Brüsselator in skalierten Einheiten mit
(a) $[\mathrm{A}]=\val{s113-pt-a1}$, $[\mathrm{B}]=\val{s113-pt-b1}$ und
(b) $[\mathrm{A}]=\val{s113-pt-a2}$, $[\mathrm{B}]=\val{s113-pt-b2}$, ob das Gemisch oszilliert oder
in seinem stationären Zustand zur Ruhe kommt, und geben Sie jeweils den stationären Zustand an.}
```
Reason: the cases (a) and (b) trail after the verb particle "an" as a "für"-tail.

**F171** · Where: ch11_03_practice.tex:47–48 · Severity: suggestion · Pattern: E
Now:
```tex
und welche Werte haben
$[\mathrm{X}]$ und $[\mathrm{Y}]$ dort, aus der Phasenebene abgelesen?}
```
Proposed:
```tex
und welche Werte von
$[\mathrm{X}]$ und $[\mathrm{Y}]$ lesen Sie dort aus der Phasenebene ab?}
```
Reason: the trailing participle "aus der Phasenebene abgelesen" is an English afterthought.

**F172** · Where: ch11_03_practice.tex:55–57 · Severity: suggestion · Pattern: D
Now:
```tex
$k_2[\mathrm{X}]-k_3\ln[\mathrm{X}]+k_2[\mathrm{Y}]-k_1[\mathrm{A}]\ln[\mathrm{Y}]$ entlang keiner
Lösung der Lotka-Volterra-Geschwindigkeitsgleichungen, Gl.~\ref{eq-ch11-osc-lv}, mit konstantem
$[\mathrm{A}]$ ändert.
```
Proposed:
```tex
$k_2[\mathrm{X}]-k_3\ln[\mathrm{X}]+k_2[\mathrm{Y}]-k_1[\mathrm{A}]\ln[\mathrm{Y}]$ entlang jeder
Lösung der Lotka-Volterra-Geschwindigkeitsgleichungen (Gl.~\ref{eq-ch11-osc-lv}) mit konstantem
$[\mathrm{A}]$ nicht ändert.
```
Reason: "entlang keiner Lösung … ändert" renders "along no solution"; German negates the verb.

### ch11_03_solutions.tex

**F173** · Where: ch11_03_solutions.tex:34 · Severity: suggestion · Pattern: B
Now:
```tex
muss das zu Beginn zugegebene Bromid, \SI{\val{s113-br-M}}{\mole\per\litre}, unter
```
Proposed:
```tex
muss das zu Beginn zugegebene Bromid (\SI{\val{s113-br-M}}{\mole\per\litre}) unter
```
Reason: comma apposition of a value between subject and complement.

**F174** · Where: ch11_03_solutions.tex:62 · Severity: suggestion · Pattern: D
Now:
```tex
${}=\val{s113-pe-fx1}$ und die von Y gleich $\val{s113-bB}
```
Proposed:
```tex
${}=\val{s113-pe-fx1}$ und die von Y $\val{s113-bB}
```
Reason: "beträgt … und die von Y gleich" mixes two constructions in one gapped clause.

**F175** · Where: ch11_03_solutions.tex:68–69 · Severity: suggestion · Pattern: B
Now:
```tex
mit Schritten von \val{s113-dt}, ein
Verhältnis von \val{s113-pe-errratio}.
```
Proposed:
```tex
mit Schritten von \val{s113-dt}; das ist ein
Verhältnis von \val{s113-pe-errratio}.
```
Reason: trailing apposition; two values in a row with only a comma.

**F176** · Where: ch11_03_solutions.tex:75 · Severity: suggestion · Pattern: B
Now:
```tex
$1+\val{s113-pt-a1}^2=\val{s113-pt-thr1}$, über $[\mathrm{B}]=\val{s113-pt-b1}$; das Gemisch
```
Proposed:
```tex
$1+\val{s113-pt-a1}^2=\val{s113-pt-thr1}$ und damit über $[\mathrm{B}]=\val{s113-pt-b1}$; das Gemisch
```
Reason: verbless comparative tail between two formulas.

**F177** · Where: ch11_03_solutions.tex:78–81 · Severity: suggestion · Pattern: B
Now:
```tex
$1+\val{s113-pt-a2}^2=\val{s113-pt-thr2}$, unter
$[\mathrm{B}]=\val{s113-pt-b2}$; der stationäre Zustand,
$[\mathrm{X}]=\val{s113-pt-a2}$, $[\mathrm{Y}]=\val{s113-pt-b2}/\val{s113-pt-a2}=\val{s113-pt-yss2}$,
ist also instabil,
```
Proposed:
```tex
$1+\val{s113-pt-a2}^2=\val{s113-pt-thr2}$ und damit unter
$[\mathrm{B}]=\val{s113-pt-b2}$; der stationäre Zustand bei
$[\mathrm{X}]=\val{s113-pt-a2}$, $[\mathrm{Y}]=\val{s113-pt-b2}/\val{s113-pt-a2}=\val{s113-pt-yss2}$
ist also instabil,
```
Reason: as F176, and two formulas as an apposition between subject and verb.

**F178** · Where: ch11_03_solutions.tex:83–85 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Schleife, die auf ihrer linken Seite erstiegen und dann entlang ihres
oberen Rands und ihrer langen diagonalen Kante zu größerem $[\mathrm{X}]$ hin durchquert wird, wird
im Uhrzeigersinn durchlaufen.
```
Proposed:
```tex
Die Schleife wird auf ihrer linken Seite erstiegen und dann entlang ihres
oberen Rands und ihrer langen diagonalen Kante zu größerem $[\mathrm{X}]$ hin durchquert; sie wird
also im Uhrzeigersinn durchlaufen.
```
Reason: a 25-word relative clause before the verb, ending in "wird, wird".

**F179** · Where: ch11_03_solutions.tex:116 · Severity: should-fix · Pattern: C
Now:
```tex
jede Trajektorie bleibt auf einer Kurve, auf der sie einen festen Wert hat.
```
Proposed:
```tex
jede Trajektorie bleibt auf einer Kurve, auf der die Größe einen festen Wert hat.
```
Reason: "sie" can point to "Trajektorie" or "Größe"; only the second is meant.

**F180** · Where: ch11_03_solutions.tex:131–132 · Severity: suggestion · Pattern: B
Now:
```tex
$[\mathrm{X}]$, unter \val{s113-lv-xss}, und durchläuft seine größten Werte, bis
\val{s113-c-avxmax}, schnell;
```
Proposed:
```tex
$[\mathrm{X}]$ unter \val{s113-lv-xss} und durchläuft seine größten Werte (bis
\val{s113-c-avxmax}) schnell;
```
Reason: two comma insertions with values break the sentence into fragments.

**F181** · Where: ch11_03_solutions.tex:136–137 · Severity: suggestion · Pattern: B
Now:
```tex
mit Schritten von \val{s113-c-dtb}, ein
Verhältnis von \val{s113-c-incratio}.
```
Proposed:
```tex
mit Schritten von \val{s113-c-dtb}; das ist ein
Verhältnis von \val{s113-c-incratio}.
```
Reason: as F175.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 2 | 11 | 13 |
| B trailing appositions, formulas or values misplaced (§3c) | 26 | 70 | 96 |
| C nested relatives, participle chains, ambiguous pronouns | 15 | 9 | 24 |
| D calques | 2 | 9 | 11 |
| E English information order | 12 | 19 | 31 |
| F same stem twice | 0 | 3 | 3 |
| G nominal style | 0 | 3 | 3 |
| **Total** | **57** | **124** | **181** |

By file: opener 0; 11.1 text 43, practice 15, solutions 9; 11.2 text 46, practice 9, solutions 7; 11.3 text 35,
practice 8, solutions 9.

Paragraphs: 198 units (prose blocks of the three sections and the opener, each with its captions and boxes as
separate blocks, and each practice item and solution counted once; counted by script). 46 contain at least one
should-fix: **23.2 %**. With suggestions, 124 units (62.6 %) carry a flag.

Not flagged on purpose: short "die die" and "der der" relatives that read normally ("mit der der Schritt …
relaxiert"), "Logarithmieren beider Seiten ergibt" and similar nominalized operations that `stil_de.md` §3a
endorses, the book's "wir"/"Sie" register, titles, captions whose nominal style is the caption convention, locked
terms, and the many sentences that are merely phrased differently from how I would phrase them. Three candidate
flags were dropped because every rewrite I found would have left a personal pronoun with two referents (11.1
derivation, "mit der reduzierten Masse anstelle der Molekülmasse"; 11.2 Aus der Praxis, "Sul1 setzt den Wirkstoff
… um, gegenüber …"; 11.3, "ist der Brüsselator, mit vier Schritten").

## Verdict

Chapter 11 is correct German with clean terminology, but to a German professor of physical chemistry it reads more
like a translation than Chapter 10: about one paragraph in four has a should-fix (Chapter 10: one in six). As there,
the dominant fault is the English placement of appositions, formulas and values after the verb or after the wrong
noun (§3c, P4), more than half of all flags. English information order and participle insertions come next, and
this chapter has more pronouns that can point to two nouns (F88, F108, F125, F143, F148, F162, F179), one of which
inverts the meaning (F148: "kehrt zu ihm zurück" can mean the starting point). The stiffness clusters in the
number-carrying prose of 11.1 (collision counts, Eyring parameters for sucrose) and 11.2 (acid catalysis, enzyme
constants, fit statistics) and in the longer practice statements. The qualitative passages, the misconception boxes,
the Lotka–Volterra and Brusselator discussion and the BZ wave paragraph read naturally.

## For OS

No fluency flag needs OS for its meaning. Every proposal was checked against `book/src/ch11_*.tex`; each keeps all
statements, conditions, signs and numbers. Some rewrites add a single connective that the English carries by word
order or punctuation: "also" (F13, F15, F59, F67, F93, F136, F166, F178), "und damit" (F7, F19, F77, F84, F91, F104,
F127, F176, F177), "dagegen" (F106), "allerdings" (F150, for "obwohl"), "auch" (F52), "jeweils"
(F170), "dann" (F106), "der Quelle" (F70, for "its authors").

One item outside the fluency checker's remit, for OS or the term-base owner:

1. Term base vs. text, 11.2: the term base locks "katalytische Proficiency" for *catalytic proficiency* (Section C,
   marked weak evidence), but `ch11_02.tex` and F99 use "katalytische Leistungsfähigkeit" with the English gloss.
   The text reads better; if it stands, the term-base row should change. Not flagged as a fluency error, and F99
   keeps the text's term.
