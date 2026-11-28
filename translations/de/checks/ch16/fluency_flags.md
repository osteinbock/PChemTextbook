# Fluency flags, Chapter 16 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: CLAUDE.md, `translations/de/agents/checker_fluency_de.md`, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/spec/termbase_de_book.md` (sections A, D, G
  read closely; the rest for locked terms), `translations/de/checks/ch10/fluency_sample_os.md`; format model
  `translations/de/checks/ch10/fluency_flags.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch16_opener.tex`,
  `ch16_01.tex` … `ch16_03.tex`, `ch16_01_practice.tex` … `ch16_03_practice.tex`, `ch16_01_solutions.tex` …
  `ch16_03_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are code blocks; line breaks inside them are the file's own line breaks, so each
  **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`, `\label`,
  `\term` and all math is kept; no number is typed.
- Pronoun rule (role file 0.2): no proposal leaves a relative pronoun that can point to two nouns or be read as subject
  or object. Several flags exist only because the current text has such a pronoun (marked "pronoun" in the reason).
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, "die die", participle chains, ambiguous pronouns; (D) calques; (E) English
  information order; (F) the same stem twice; (G) nominal style.

## Flags

### ch16_01.tex

**F1** · Where: ch16_01.tex:16–17 · Severity: should-fix · Pattern: E
Now:
```tex
Ein Ring von der Größe des Benzols legt, ohne jede anpassbare Konstante, die
erste Absorption des Moleküls ins Ultraviolett, zwischen die Banden, die Benzol tatsächlich zeigt.
```
Proposed:
```tex
Ohne jede anpassbare Konstante legt ein Ring von der Größe des Benzols die
erste Absorption des Moleküls ins Ultraviolett, und zwar zwischen die Banden, die Benzol tatsächlich zeigt.
```
Reason: the inserted condition splits "legt … die Absorption", and the second direction trails as an apposition.

**F2** · Where: ch16_01.tex:25–27 · Severity: suggestion · Pattern: B
Now:
```tex
Ihre Lage ist
durch eine einzige Zahl festgelegt, den Winkel $\varphi$, der von einer gewählten Richtung aus, von
oben gesehen, gegen den Uhrzeigersinn um den Kreis gemessen wird.
```
Proposed:
```tex
Ihre Lage ist
durch eine einzige Zahl festgelegt: durch den Winkel $\varphi$, den wir von einer gewählten Richtung aus, von
oben gesehen, gegen den Uhrzeigersinn um den Kreis messen.
```
Reason: the apposition after the participle and its passive relative clause read as an English afterthought.

**F3** · Where: ch16_01.tex:33 · Severity: suggestion · Pattern: C
Now:
```tex
und sein Impuls, in jedem Augenblick längs des Kreises gerichtet, ist $p=mr\omega$.
```
Proposed:
```tex
und sein Impuls $p=mr\omega$ ist in jedem Augenblick längs des Kreises gerichtet.
```
Reason: participle insertion between subject and copula; the formula belongs at its noun (§3c).

**F4** · Where: ch16_01.tex:36–38 · Severity: should-fix · Pattern: B
Now:
```tex
Ein voller
Umlauf, der Umfang $2\pi r$ geteilt durch $r$, beträgt daher $2\pi$~rad, und ein Radiant, etwa
\SI{\val{s161-rad-deg}}{\degree}, ist der Winkel, dessen Bogen gleich dem Radius ist.
```
Proposed:
```tex
Ein voller
Umlauf beträgt daher $2\pi$~rad (der Umfang $2\pi r$ geteilt durch $r$). Ein Radiant (etwa
\SI{\val{s161-rad-deg}}{\degree}) ist der Winkel, dessen Bogen gleich dem Radius ist.
```
Reason: two comma insertions between subject and verb, joined by ", und"; "der Umfang" first reads as a new subject.

**F5** · Where: ch16_01.tex:44–45 · Severity: suggestion · Pattern: D
Now:
```tex
es ist dieselbe Art von Größe
unter demselben Symbol.
```
Proposed:
```tex
beide Male steht dasselbe Symbol
für dieselbe Art von Größe.
```
Reason: "dieselbe Art von Größe unter demselben Symbol" renders "the same kind of quantity under the same symbol".

**F6** · Where: ch16_01.tex:48–49 · Severity: should-fix · Pattern: E
Now:
```tex
Die Rotation hat auch einen eigenen Impuls, und eben diese Größe wird die Quantenmechanik
einschränken.
```
Proposed:
```tex
Die Rotation hat auch einen eigenen Impuls, und eben ihm wird die Quantenmechanik
Grenzen setzen.
```
Reason: "diese Größe wird die Quantenmechanik einschränken" first reads as "this quantity will restrict quantum mechanics".

**F7** · Where: ch16_01.tex:58 · Severity: suggestion · Pattern: C
Now:
```tex
spielt in der Rotation die Rolle, die die Masse bei der Bewegung längs einer Geraden spielt
```
Proposed:
```tex
spielt in der Rotation dieselbe Rolle wie die Masse bei der Bewegung längs einer Geraden
```
Reason: "die Rolle, die die Masse … spielt": "die die" (P3), and "spielt … spielt" twice.

**F8** · Where: ch16_01.tex:65 · Severity: suggestion · Pattern: D
Now:
```tex
Mehrere Punktmassen, die sich gemeinsam um eine Achse drehen, addieren ihre Trägheitsmomente, weil
```
Proposed:
```tex
Drehen sich mehrere Punktmassen gemeinsam um eine Achse, so addieren sich ihre Trägheitsmomente, weil
```
Reason: "Punktmassen … addieren ihre Trägheitsmomente" renders "add their moments of inertia"; the masses do not add anything.

**F9** · Where: ch16_01.tex:68–70 · Severity: should-fix · Pattern: A
Now:
```tex
Der Drehimpuls ändert sich nur, wenn ein
\term{Drehmoment} wirkt, also eine Kraft in einem Abstand von der Achse längs des Kreises schiebt,
so wie sich der Impuls nur ändert, wenn eine Kraft wirkt.
```
Proposed:
```tex
Der Drehimpuls ändert sich nur, wenn ein
\term{Drehmoment} wirkt, also wenn eine Kraft in einem Abstand von der Achse längs des Kreises schiebt.
Ebenso ändert sich der Impuls nur, wenn eine Kraft wirkt.
```
Reason: without "wenn", "also eine Kraft …" first reads as an apposition to "Drehmoment" until the verb "schiebt" arrives.

**F10** · Where: ch16_01.tex:78–79 · Severity: should-fix · Pattern: B
Now:
```tex
In Analogie zur kinetischen Energie der Bewegung längs
einer Geraden, $E=p^2/(2m)$, steht das Trägheitsmoment
```
Proposed:
```tex
In Analogie zur kinetischen Energie $E=p^2/(2m)$ der Bewegung längs
einer Geraden steht das Trägheitsmoment
```
Reason: OS's P4 pattern: the formula names "der kinetischen Energie", not "einer Geraden".

**F11** · Where: ch16_01.tex:86–87 · Severity: should-fix · Pattern: B
Now:
```tex
Dies ist eine Energie, weil $\hbar$ die Einheit eines Drehimpulses hat, $\mathrm{J\,s}$, und für ein
Elektron ist diese Größenordnung groß.
```
Proposed:
```tex
Dies ist eine Energie, weil $\hbar$ die Einheit eines Drehimpulses hat ($\mathrm{J\,s}$). Für ein
Elektron ist diese Größenordnung groß.
```
Reason: the unit trails after the verb, and ", und für ein Elektron" seems to continue the "weil" clause.

**F12** · Where: ch16_01.tex:94–95 · Severity: suggestion · Pattern: D
Now:
```tex
Mit $\hbar$ auf fünf
signifikante Stellen, für ein Ergebnis mit vier Stellen, ist dann
```
Proposed:
```tex
Rechnen wir mit $\hbar$ auf fünf
signifikante Stellen, damit das Ergebnis vier Stellen hat, so ist
```
Reason: "für ein Ergebnis mit vier Stellen" renders "for a four-figure result" and has no verb to hang on.

**F13** · Where: ch16_01.tex:112 · Severity: should-fix · Pattern: E
Now:
```tex
Längs des Rings mit der Bogenlänge $s=r\varphi$ gemessen, bewegt sich das Teilchen wie das freie
```
Proposed:
```tex
Messen wir den Weg längs des Rings mit der Bogenlänge $s=r\varphi$, so bewegt sich das Teilchen wie das freie
```
Reason: "des Rings mit der Bogenlänge" first reads as a ring that has an arc length; the participle has no object.

**F14** · Where: ch16_01.tex:118 · Severity: suggestion · Pattern: D
Now:
```tex
Um sie im Winkel zu schreiben, verwenden wir die Kettenregel, Gl.~\ref{eq-ch00-clc-chain}.
```
Proposed:
```tex
Um sie durch den Winkel auszudrücken, verwenden wir die Kettenregel (Gl.~\ref{eq-ch00-clc-chain}).
```
Reason: "im Winkel schreiben" renders "write it in the angle".

**F15** · Where: ch16_01.tex:124 · Severity: should-fix · Pattern: C
Now:
```tex
Derselbe Schritt, auf $\mathrm{d}\psi/\mathrm{d}s$ angewandt, mit konstantem $r$ auf dem Ring, ergibt
```
Proposed:
```tex
Wenden wir denselben Schritt auf $\mathrm{d}\psi/\mathrm{d}s$ an, wobei $r$ auf dem Ring konstant ist, so ergibt sich
```
Reason: two stacked insertions between subject and verb.

**F16** · Where: ch16_01.tex:141–143 · Severity: should-fix · Pattern: B
Now:
```tex
werden sie auf dem Ring zu komplexen Exponentialfunktionen des Winkels,
$\psi=A\,\mathrm{e}^{\mathrm{i}m_l\varphi}$, wobei $A$ eine Konstante ist und $m_l$, die
Phasenänderung pro Radiant, vorerst eine beliebige reelle Zahl.
```
Proposed:
```tex
werden sie auf dem Ring zu komplexen Exponentialfunktionen
$\psi=A\,\mathrm{e}^{\mathrm{i}m_l\varphi}$ des Winkels. Dabei ist $A$ eine Konstante und $m_l$ die
Phasenänderung pro Radiant, vorerst eine beliebige reelle Zahl.
```
Reason: the formula stands after "des Winkels" instead of at "Exponentialfunktionen"; the "wobei" clause then nests a second apposition.

**F17** · Where: ch16_01.tex:157–163 · Severity: should-fix · Pattern: B
Now:
```tex
Die
Wellenfunktion muss daher
\begin{equation}
  \psi(\varphi+2\pi)=\psi(\varphi)
  \label{eq-ch16-rin-cyclic}
\end{equation}
erfüllen, die \term{periodische Randbedingung}.
```
Proposed:
```tex
Die
Wellenfunktion muss daher die \term{periodische Randbedingung}
\begin{equation}
  \psi(\varphi+2\pi)=\psi(\varphi)
  \label{eq-ch16-rin-cyclic}
\end{equation}
erfüllen.
```
Reason: the defined term trails after "erfüllen" and reads like the start of a relative clause; §3c allows the display next to its noun.

**F18** · Where: ch16_01.tex:245–247 · Severity: suggestion · Pattern: A
Now:
```tex
Das Vorzeichen von $m_l$
gibt den Umlaufsinn an, positiv gegen den Uhrzeigersinn und negativ im Uhrzeigersinn, von der
positiven $z$-Achse aus gesehen, und sein Betrag zählt die Einheiten des Drehimpulses.
```
Proposed:
```tex
Das Vorzeichen von $m_l$
gibt den Umlaufsinn an: positiv gegen den Uhrzeigersinn und negativ im Uhrzeigersinn, von der
positiven $z$-Achse aus gesehen. Der Betrag von $m_l$ zählt die Einheiten des Drehimpulses.
```
Reason: after the chain, "sein Betrag" can point to "Vorzeichen" as well as to $m_l$ (pronoun).

**F19** · Where: ch16_01.tex:265 · Severity: suggestion · Pattern: B
Now:
```tex
ist das die klassische Energie $L^2/(2I)$ aus Gl.~\ref{eq-ch16-rin-classical}, unverändert;
```
Proposed:
```tex
ist das unverändert die klassische Energie $L^2/(2I)$ aus Gl.~\ref{eq-ch16-rin-classical};
```
Reason: the trailing ", unverändert" is an English afterthought.

**F20** · Where: ch16_01.tex:292 · Severity: suggestion · Pattern: B
Now:
```tex
Seine Wellenfunktion, $\psi_0=(2\pi)^{-1/2}$, ist
```
Proposed:
```tex
Seine Wellenfunktion $\psi_0=(2\pi)^{-1/2}$ ist
```
Reason: a formula at its noun needs no commas in German (as in Chapter 10, F43).

**F21** · Where: ch16_01.tex:304–305 · Severity: suggestion · Pattern: B
Now:
```tex
$h^2/(8m_\mathrm{e}(2\pi r)^2)=\hbar^2/(8m_\mathrm{e}r^2)$, ein Viertel der Energieeinheit des
Rings oder \SI{\val{s161-box1}}{\electronvolt}.
```
Proposed:
```tex
$h^2/(8m_\mathrm{e}(2\pi r)^2)=\hbar^2/(8m_\mathrm{e}r^2)$; das ist ein Viertel der Energieeinheit des
Rings oder \SI{\val{s161-box1}}{\electronvolt}.
```
Reason: trailing apposition after the result.

**F22** · Where: ch16_01.tex:309 · Severity: suggestion · Pattern: A
Now:
```tex
überhaupt nicht lokalisiert und zahlt dafür keine kinetische Energie, und sein scharfes $L_z=0$
```
Proposed:
```tex
überhaupt nicht lokalisiert und zahlt dafür keine kinetische Energie. Sein scharfes $L_z=0$
```
Reason: third statement chained with ", und" after a semicolon clause.

**F23** · Where: ch16_01.tex:320–323 · Severity: should-fix · Pattern: A
Now:
```tex
(Abschnitt~\ref{sec-ch14-schrodinger}) ist jeder von ihnen eine laufende Welle, deren Wellenberge um
den Ring wandern, gegen den Uhrzeigersinn für positives $m_l$ und im Uhrzeigersinn für negatives
$m_l$, während ihre Wahrscheinlichkeitsdichte gleichmäßig bleibt, wie bei der laufenden Welle des
freien Teilchens dort.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch14-schrodinger}) ist jeder von ihnen eine laufende Welle, deren Wellenberge um
den Ring wandern: gegen den Uhrzeigersinn für positives $m_l$ und im Uhrzeigersinn für negatives
$m_l$. Die Wahrscheinlichkeitsdichte bleibt dabei gleichmäßig, wie bei der laufenden Welle des
freien Teilchens dort.
```
Reason: 55 words with relative clause, two trailing directions and a "während" clause whose "ihre" has three candidates (pronoun).

**F24** · Where: ch16_01.tex:333–335 · Severity: suggestion · Pattern: F
Now:
```tex
Umlauf im Mittel $\tfrac12$ ergeben, wie das Sinusquadrat des Kastens
(Abschnitt~\ref{sec-ch15-box}), ergibt jedes Integral von 0 bis $2\pi$ den Wert $\pi$, und normiert
werden die beiden zu $\pi^{-1/2}\cos m_l\varphi$ und $\pi^{-1/2}\sin m_l\varphi$.
```
Proposed:
```tex
Umlauf im Mittel $\tfrac12$ betragen, wie das Sinusquadrat des Kastens
(Abschnitt~\ref{sec-ch15-box}), hat jedes Integral von 0 bis $2\pi$ den Wert $\pi$. Normiert
lauten die beiden Funktionen $\pi^{-1/2}\cos m_l\varphi$ und $\pi^{-1/2}\sin m_l\varphi$.
```
Reason: "ergeben … ergibt" back to back; "normiert werden die beiden zu" renders "normalized the two become".

**F25** · Where: ch16_01.tex:350–351 · Severity: should-fix · Pattern: D
Now:
```tex
Die laufenden Wellen halten den Drehimpuls scharf, die stehenden Wellen die Knoten
im Raum fest;
```
Proposed:
```tex
Bei den laufenden Wellen ist der Drehimpuls scharf, bei den stehenden Wellen liegen die Knoten
im Raum fest;
```
Reason: the elided verb joins "halten … scharf" and "halten … fest", two different verbs; the reader looks for a second verb.

**F26** · Where: ch16_01.tex:351–352 · Severity: suggestion · Pattern: E
Now:
```tex
Eine
Wahrscheinlichkeit für ein Stück des Rings etwa ist
```
Proposed:
```tex
So ist
etwa die Wahrscheinlichkeit für ein Stück des Rings
```
Reason: "etwa" after the subject is English placement ("A probability …, for example, …").

**F27** · Where: ch16_01.tex:358–359 · Severity: should-fix · Pattern: C
Now:
```tex
zu einer Wolke bei, die sich die allgemeine Chemie über den ganzen Ring verteilt
vorstellt.
```
Proposed:
```tex
zu einer Wolke bei, die nach dem Bild der allgemeinen Chemie über den ganzen Ring verteilt
ist.
```
Reason: "die sich die allgemeine Chemie … vorstellt": "die die" with two singular feminines, subject and object not marked (pronoun).

**F28** · Where: ch16_01.tex:363–364 · Severity: suggestion · Pattern: B
Now:
```tex
durch die Kohlenstoffkerne hat also einen Radius gleich der C-C-Bindungslänge,
$r=\SI{\val{s161-r-pm}}{\pico\metre}$.
```
Proposed:
```tex
durch die Kohlenstoffkerne hat also einen Radius $r=\SI{\val{s161-r-pm}}{\pico\metre}$
gleich der C-C-Bindungslänge.
```
Reason: the value names "Radius" and belongs at it (§3c).

**F29** · Where: ch16_01.tex:380–381 · Severity: should-fix · Pattern: C
Now:
```tex
Das Photon, das sie
liefert, hat die Wellenlänge
```
Proposed:
```tex
Ein Photon mit dieser Energie hat die Wellenlänge
```
Reason: "das sie liefert" can mean the photon supplies the energy or the energy supplies the photon (pronoun).

**F30** · Where: ch16_01.tex:419–420 · Severity: suggestion · Pattern: C
Now:
```tex
gemessenen Ultraviolettspektrum des Benzols vergleichen, das drei Banden hat
(Tabelle~\ref{tab-ch16-rin-bands}).
```
Proposed:
```tex
gemessenen Ultraviolettspektrum des Benzols vergleichen. Das Spektrum hat drei Banden
(Tabelle~\ref{tab-ch16-rin-bands}).
```
Reason: "das" can point to "Ultraviolettspektrum" or to "Benzols" (pronoun).

**F31** · Where: ch16_01.tex:424 · Severity: suggestion · Pattern: B
Now:
```tex
einzige Übergang des Modells, bei \SI{\val{s161-lam}}{\nano\metre}, liegt zwischen ihnen,
```
Proposed:
```tex
einzige Übergang des Modells liegt mit \SI{\val{s161-lam}}{\nano\metre} zwischen ihnen:
```
Reason: comma apposition of a value between subject and verb; the colon introduces the two distances that follow.

**F32** · Where: ch16_01.tex:454–455 · Severity: should-fix · Pattern: B
Now:
```tex
Modells, von $m_l=0$ nach $\pm2$, kostet vier Einheiten, \SI{\val{s161-E2}}{\electronvolt} oder
\SI{\val{s161-next-nm}}{\nano\metre}, jenseits sogar der starken Bande; im Bereich der Tabelle sagt
```
Proposed:
```tex
Modells (von $m_l=0$ nach $\pm2$) kostet vier Einheiten, also \SI{\val{s161-E2}}{\electronvolt} oder
\SI{\val{s161-next-nm}}{\nano\metre}; das liegt sogar jenseits der starken Bande. Im Bereich der Tabelle sagt
```
Reason: four appositions in one clause; "jenseits sogar der starken Bande" hangs on nothing.

**F33** · Where: ch16_01.tex:475–476 · Severity: should-fix · Pattern: B
Now:
```tex
Die π-Elektronen insgesamt laufen dann um den Ring um, ein
\term{Ringstrom}, und das ist die anerkannte Erklärung für mehrere ungewöhnliche magnetische
```
Proposed:
```tex
Die π-Elektronen laufen dann insgesamt um den Ring um. Dieser
\term{Ringstrom} ist die anerkannte Erklärung für mehrere ungewöhnliche magnetische
```
Reason: the defined term as a trailing nominative apposition, then ", und das ist".

### ch16_01_practice.tex

**F34** · Where: ch16_01_practice.tex:16 · Severity: should-fix · Pattern: B
Now:
```tex
beschreiben, einem zur Veranschaulichung gewählten Radius.
```
Proposed:
```tex
beschreiben; der Radius ist zur Veranschaulichung gewählt.
```
Reason: trailing dative apposition after the verb (as Chapter 10, F60).

**F35** · Where: ch16_01_practice.tex:27–28 · Severity: suggestion · Pattern: B
Now:
```tex
Ein Elektron bewegt sich auf einem Ring von der Größe des Benzols,
$r=\SI{\val{s161-r-pm}}{\pico\metre}$, im Zustand mit $m_l=3$.
```
Proposed:
```tex
Ein Elektron bewegt sich im Zustand mit $m_l=3$ auf einem Ring von der Größe des Benzols
($r=\SI{\val{s161-r-pm}}{\pico\metre}$).
```
Reason: the state trails after a formula apposition.

**F36** · Where: ch16_01_practice.tex:33–37 · Severity: should-fix · Pattern: E
Now:
```tex
Integriert
man $|\psi|^2$ wie beim Kasten in Abschnitt~\ref{sec-ch15-box}, mit
$\cos^2\varphi=\tfrac12(1+\cos2\varphi)$, so ergibt sich die Wahrscheinlichkeit, das Elektron
innerhalb eines Winkels $\alpha$ zu beiden Seiten von $\varphi=0$ anzutreffen, zu
$(\alpha+\tfrac12\sin2\alpha)/\pi$.
```
Proposed:
```tex
Integriert
man $|\psi|^2$ wie beim Kasten in Abschnitt~\ref{sec-ch15-box} mit
$\cos^2\varphi=\tfrac12(1+\cos2\varphi)$, so erhält man $(\alpha+\tfrac12\sin2\alpha)/\pi$ als
Wahrscheinlichkeit, das Elektron innerhalb eines Winkels $\alpha$ zu beiden Seiten von $\varphi=0$
anzutreffen.
```
Reason: "ergibt sich X … zu Y" spans a 15-word infinitive; the result belongs before its long description.

**F37** · Where: ch16_01_practice.tex:46–47 · Severity: suggestion · Pattern: B
Now:
```tex
die tiefste Absorption des Modells genau beim ersten Maximum der schwächeren Gasbande des Benzols,
\SI{\val{s161-weaker-eV}}{\electronvolt} (Tabelle~\ref{tab-ch16-rin-bands})?
```
Proposed:
```tex
die tiefste Absorption des Modells genau beim ersten Maximum der schwächeren Gasbande des Benzols
(\SI{\val{s161-weaker-eV}}{\electronvolt}, Tabelle~\ref{tab-ch16-rin-bands})?
```
Reason: the value trails after "des Benzols" as a comma apposition.

**F38** · Where: ch16_01_practice.tex:54–57 · Severity: should-fix · Pattern: B
Now:
```tex
{Ein starrer Körper dreht sich um eine feste Achse, mit dem
Trägheitsmoment $I=\val{s161-p7-I-m}\times10^{\val{s161-p7-I-e}}\ \mathrm{kg\,m^2}$ und dem
Drehimpuls $L=\val{s161-p7-L-m}\times10^{\val{s161-p7-L-e}}\ \mathrm{J\,s}$, Werten, die zur
Veranschaulichung in der Größenordnung eines kleinen Moleküls gewählt sind.
```
Proposed:
```tex
{Ein starrer Körper mit dem
Trägheitsmoment $I=\val{s161-p7-I-m}\times10^{\val{s161-p7-I-e}}\ \mathrm{kg\,m^2}$ und dem
Drehimpuls $L=\val{s161-p7-L-m}\times10^{\val{s161-p7-L-e}}\ \mathrm{J\,s}$ dreht sich um eine feste Achse. Die Werte sind zur
Veranschaulichung in der Größenordnung eines kleinen Moleküls gewählt.
```
Reason: two "mit" tails after the verb, then the trailing apposition ", Werten, die".

**F39** · Where: ch16_01_practice.tex:65 · Severity: suggestion · Pattern: B
Now:
```tex
keine Eigenfunktion von $\hat{L}_z$, Gl.~\ref{eq-ch16-rin-lzop}, ist.
```
Proposed:
```tex
keine Eigenfunktion von $\hat{L}_z$ (Gl.~\ref{eq-ch16-rin-lzop}) ist.
```
Reason: the comma apposition leaves "ist" alone after the reference.

**F40** · Where: ch16_01_practice.tex:72–73 · Severity: suggestion · Pattern: B
Now:
```tex
auf einem Ring von der Größe des Benzols,
$r=\SI{\val{s161-r-pm}}{\pico\metre}$, die Energieeinheit in Millielektronenvolt;
```
Proposed:
```tex
auf einem Ring von der Größe des Benzols
($r=\SI{\val{s161-r-pm}}{\pico\metre}$) die Energieeinheit in Millielektronenvolt;
```
Reason: the formula apposition separates "Berechnen Sie" from its object.

### ch16_01_solutions.tex

**F41** · Where: ch16_01_solutions.tex:20–21 · Severity: suggestion · Pattern: B
Now:
```tex
an dem die Enden zusammenkommen, zwei Werte,
das $+1$- und das $-1$-Fache derselben Zahl, und dort keine Ableitung;
```
Proposed:
```tex
an dem die Enden zusammenkommen, zwei Werte
(das $+1$- und das $-1$-Fache derselben Zahl) und dort keine Ableitung;
```
Reason: the apposition makes "und dort keine Ableitung" look like a third item of a list.

**F42** · Where: ch16_01_solutions.tex:65–66 · Severity: suggestion · Pattern: B
Now:
```tex
die Wahrscheinlichkeit ist also der Anteil
des Rings, der überdeckt wird, $(\pi/3)/(2\pi)=1/6$ oder \val{s161-p4-Pu}.
```
Proposed:
```tex
die Wahrscheinlichkeit ist also gleich dem überdeckten Anteil
des Rings: $(\pi/3)/(2\pi)=1/6$ oder \val{s161-p4-Pu}.
```
Reason: the formula trails after a relative clause.

**F43** · Where: ch16_01_solutions.tex:68–69 · Severity: should-fix · Pattern: D
Now:
```tex
das Elektron ist also in der stehenden Welle etwa \val{s161-p4-ratio}-mal so
wahrscheinlich näher an Kohlenstoff 1 anzutreffen wie in der laufenden Welle
```
Proposed:
```tex
die Wahrscheinlichkeit, das Elektron näher an Kohlenstoff 1 anzutreffen, ist also in der stehenden Welle etwa \val{s161-p4-ratio}-mal so
groß wie in der laufenden Welle
```
Reason: "X-mal so wahrscheinlich anzutreffen" renders "X times as likely to be found".

**F44** · Where: ch16_01_solutions.tex:78–80 · Severity: suggestion · Pattern: C
Now:
```tex
Eine so
kleine Änderung des angenommenen Radius, weit innerhalb des Spielraums, den wir bei der Lage der
Elektronen haben, schiebt die Vorhersage auf eine gemessene Bande;
```
Proposed:
```tex
Eine so
kleine Änderung des angenommenen Radius schiebt die Vorhersage auf eine gemessene Bande. Die Änderung liegt dabei weit innerhalb des Spielraums, den wir bei der Lage der
Elektronen haben;
```
Reason: a 14-word insertion with a relative clause between subject and verb.

**F45** · Where: ch16_01_solutions.tex:91 · Severity: should-fix · Pattern: C
Now:
```tex
$\mathrm{e}^{-2\mathrm{i}\varphi}$, die dieselbe Energie $4\hbar^2/(2I)$ haben;
```
Proposed:
```tex
$\mathrm{e}^{-2\mathrm{i}\varphi}$, und diese beiden Zustände haben dieselbe Energie $4\hbar^2/(2I)$;
```
Reason: "die" can point to the two exponentials or to "Kombinationen"; the English means the exponentials (pronoun).

**F46** · Where: ch16_01_solutions.tex:122–123 · Severity: should-fix · Pattern: C
Now:
```tex
jeden mit der Wahrscheinlichkeit,
die das Quadrat des Koeffizienten angibt, $(2^{-1/2})^2=1/2$.
```
Proposed:
```tex
jeden mit einer Wahrscheinlichkeit
gleich dem Quadrat des Koeffizienten, $(2^{-1/2})^2=1/2$.
```
Reason: "die das Quadrat … angibt": subject and object not marked (pronoun), and the value trails after it.

**F47** · Where: ch16_01_solutions.tex:136–137 · Severity: suggestion · Pattern: D
Now:
```tex
die Stufen seines Drehimpulses beginnen, in den
kontinuierlichen Bereich der klassischen Rotation zu verschwimmen;
```
Proposed:
```tex
die Stufen seines Drehimpulses gehen allmählich in den
kontinuierlichen Bereich der klassischen Rotation über;
```
Reason: "beginnen, in … zu verschwimmen" renders "begin to blur into".

**F48** · Where: ch16_01_solutions.tex:156 · Severity: should-fix · Pattern: C
Now:
```tex
sich demnach die Lücke, die die tiefste Absorption überwinden muss, weil
```
Proposed:
```tex
sich demnach die Lücke, die bei der tiefsten Absorption zu überwinden ist, weil
```
Reason: "die Lücke, die die … Absorption": "die die" with two feminine singulars (P3, pronoun).

### ch16_02.tex

**F49** · Where: ch16_02.tex:8–9 · Severity: should-fix · Pattern: C
Now:
```tex
Ein p-Elektron in einem Atom hat die Quantenzahl $l=1$, die Kennzeichnung, die die allgemeine
Chemie den p-Orbitalen gibt.
```
Proposed:
```tex
Ein p-Elektron in einem Atom hat die Quantenzahl $l=1$; mit diesem Wert kennzeichnet die allgemeine
Chemie die p-Orbitale.
```
Reason: trailing apposition plus "die die" with two feminine singulars (P3, pronoun).

**F50** · Where: ch16_02.tex:20 · Severity: suggestion · Pattern: A
Now:
```tex
Kreuzprodukt heißt, und in der Quantenmechanik kommutieren die Komponenten dieses Produkts nicht
```
Proposed:
```tex
Kreuzprodukt heißt. In der Quantenmechanik kommutieren die Komponenten dieses Produkts nicht
```
Reason: the decisive statement is chained to a definition with ", und".

**F51** · Where: ch16_02.tex:22 · Severity: suggestion · Pattern: D
Now:
```tex
verfolgen wir es in die Quantenmechanik,
```
Proposed:
```tex
übertragen wir es in die Quantenmechanik,
```
Reason: "verfolgen in" renders "follow it into".

**F52** · Where: ch16_02.tex:36–37 · Severity: should-fix · Pattern: B
Now:
```tex
Ein Pfeil im Raum ist durch drei Zahlen festgelegt, seine Komponenten längs der $x$-, $y$- und
$z$-Achse, und wir schreiben ihn als Tripel
```
Proposed:
```tex
Ein Pfeil im Raum ist durch drei Zahlen festgelegt: seine Komponenten längs der $x$-, $y$- und
$z$-Achse. Wir schreiben ihn als Tripel
```
Reason: nominative apposition after the participle, then ", und wir" (as Chapter 10, F3).

**F53** · Where: ch16_02.tex:42–44 · Severity: suggestion · Pattern: B
Now:
```tex
Die Komponente $a_x$ ist der Schatten, den der Pfeil auf die $x$-Achse wirft, negativ, wenn der
Schatten zu negativem $x$ zeigt; Abschnitt~\ref{sec-ch01-speeds} hat eine solche Komponente
verwendet, das $v_x$ der Geschwindigkeit eines Moleküls.
```
Proposed:
```tex
Die Komponente $a_x$ ist der Schatten, den der Pfeil auf die $x$-Achse wirft. Zeigt der
Schatten zu negativem $x$, so ist $a_x$ negativ. Abschnitt~\ref{sec-ch01-speeds} hat eine solche Komponente
verwendet: das $v_x$ der Geschwindigkeit eines Moleküls.
```
Reason: two trailing appositions ("negativ, wenn …"; "das $v_x$ …") in one sentence.

**F54** · Where: ch16_02.tex:44–45 · Severity: suggestion · Pattern: C
Now:
```tex
Der Satz des Pythagoras, einmal in der
$xy$-Ebene und noch einmal mit $z$ angewandt, ergibt die Länge
```
Proposed:
```tex
Wendet man den Satz des Pythagoras einmal in der
$xy$-Ebene und noch einmal mit $z$ an, so ergibt sich die Länge
```
Reason: participle insertion between subject and verb.

**F55** · Where: ch16_02.tex:55 · Severity: suggestion · Pattern: F
Now:
```tex
Reihenfolge folgt einer Konvention, von der das Kreuzprodukt abhängt.
```
Proposed:
```tex
Reihenfolge richtet sich nach einer Konvention, von der das Kreuzprodukt abhängt.
```
Reason: "Reihenfolge folgt" repeats the stem.

**F56** · Where: ch16_02.tex:74 · Severity: suggestion · Pattern: A
Now:
```tex
Diese Drehwirkung ist das Drehmoment aus Abschnitt~\ref{sec-ch16-ring}, und es ist demnach das Produkt
```
Proposed:
```tex
Diese Drehwirkung ist das Drehmoment aus Abschnitt~\ref{sec-ch16-ring}. Es ist demnach das Produkt
```
Reason: the conclusion ("demnach") deserves its own sentence; the chained sentence runs to 45 words.

**F57** · Where: ch16_02.tex:118 · Severity: suggestion · Pattern: B
Now:
```tex
der Länge eins längs $x$, $(1,0,0)$, und ein Pfeil der Länge eins längs $y$, $(0,1,0)$, stehen
```
Proposed:
```tex
$(1,0,0)$ der Länge eins längs $x$ und ein Pfeil $(0,1,0)$ der Länge eins längs $y$ stehen
```
Reason: the two formula appositions make the subject read like a four-item list.

**F58** · Where: ch16_02.tex:129 · Severity: suggestion · Pattern: B
Now:
```tex
$\vect{a}\times\vect{b}$ ergibt dann neun Terme, jeder das Produkt zweier Komponenten, multipliziert mit
```
Proposed:
```tex
$\vect{a}\times\vect{b}$ ergibt dann neun Terme; jeder ist das Produkt zweier Komponenten, multipliziert mit
```
Reason: the nominative "jeder das Produkt" hangs on an accusative "neun Terme" without a verb.

**F59** · Where: ch16_02.tex:140–142 · Severity: should-fix · Pattern: B
Now:
```tex
Die $x$-Komponente
wird aus den beiden anderen Buchstaben in dieser Reihenfolge gebildet, erst $y$, dann $z$, als
$a_yb_z$, minus dasselbe Produkt mit vertauschten Buchstaben, $a_zb_y$.
```
Proposed:
```tex
Für die $x$-Komponente
nehmen wir die beiden anderen Buchstaben in dieser Reihenfolge, erst $y$, dann $z$, und bilden
$a_yb_z$; davon ziehen wir das Produkt $a_zb_y$ mit vertauschten Buchstaben ab.
```
Reason: four appositions after "gebildet"; "minus dasselbe Produkt" has no grammatical place in the sentence.

**F60** · Where: ch16_02.tex:184–185 · Severity: suggestion · Pattern: B
Now:
```tex
Einheit des Drehimpulses ist die des Produkts aus einer Strecke und einem Impuls,
$\mathrm{m}\times\mathrm{kg\,m\,s^{-1}}=\mathrm{kg\,m^2\,s^{-1}}$, also eine Joulesekunde.
```
Proposed:
```tex
Einheit des Drehimpulses ist die des Produkts aus einer Strecke und einem Impuls
($\mathrm{m}\times\mathrm{kg\,m\,s^{-1}}=\mathrm{kg\,m^2\,s^{-1}}$), also eine Joulesekunde.
```
Reason: the unit calculation is an aside; in commas it reads as the predicate.

**F61** · Where: ch16_02.tex:189–191 · Severity: should-fix · Pattern: B
Now:
```tex
Eines, das sich mit
konstanter Geschwindigkeit parallel zur $y$-Achse bewegt, in der $xy$-Ebene und mit fester
$x$-Koordinate, hat $p_x=p_z=0$ und $z=0$;
```
Proposed:
```tex
Bewegt sich ein Teilchen in der
$xy$-Ebene mit konstanter Geschwindigkeit und fester $x$-Koordinate parallel zur $y$-Achse, so hat es
$p_x=p_z=0$ und $z=0$;
```
Reason: a pronoun subject, a relative clause and a trailing apposition before the verb "hat".

**F62** · Where: ch16_02.tex:198–201 · Severity: should-fix · Pattern: C
Now:
```tex
Ein Teilchen der Masse $m$ bewegt sich auf einem Kreis mit dem Radius $r$ in der
$xy$-Ebene um die $z$-Achse, mit der Winkelgeschwindigkeit $\omega$. Seine Geschwindigkeit ist
$r\omega$, und sein Impuls hat den Betrag $mr\omega$. Wenn es, von positivem $z$ aus gesehen gegen
den Uhrzeigersinn umlaufend, den Punkt $(r,0,0)$ passiert, bewegt es sich längs $+y$,
```
Proposed:
```tex
Ein Teilchen der Masse $m$ bewegt sich mit der Winkelgeschwindigkeit $\omega$ auf einem Kreis mit dem Radius $r$ in der
$xy$-Ebene um die $z$-Achse. Seine Geschwindigkeit ist
$r\omega$, und sein Impuls hat den Betrag $mr\omega$. Läuft es, von positivem $z$ aus gesehen, gegen
den Uhrzeigersinn um, so bewegt es sich am Punkt $(r,0,0)$ längs $+y$,
```
Reason: an 11-word participle chain inside the "wenn" clause; the first sentence also trails "mit der Winkelgeschwindigkeit".

**F63** · Where: ch16_02.tex:219–220 · Severity: suggestion · Pattern: B
Now:
```tex
Bei einem Molekül addieren sich die Drehimpulse seiner Atome, jeder ein $\vect{r}\times\vect{p}$ um
den Schwerpunkt, komponentenweise zum Drehimpuls des ganzen Moleküls.
```
Proposed:
```tex
Bei einem Molekül addieren sich die Drehimpulse seiner Atome komponentenweise zum Drehimpuls des
ganzen Moleküls; jeder ist ein $\vect{r}\times\vect{p}$ um den Schwerpunkt.
```
Reason: absolute nominative apposition inside the clause.

**F64** · Where: ch16_02.tex:235–236 · Severity: suggestion · Pattern: D
Now:
```tex
Schreibt man $\hat{L}_z$ mit dem Winkel $\varphi$
um die $z$-Achse anstelle von $x$ und $y$, so wird daraus
```
Proposed:
```tex
Drückt man $\hat{L}_z$ durch den Winkel $\varphi$
um die $z$-Achse statt durch $x$ und $y$ aus, so wird daraus
```
Reason: "mit dem Winkel schreiben" renders "written with the angle".

**F65** · Where: ch16_02.tex:245–247 · Severity: should-fix · Pattern: C
Now:
```tex
Das ist derselbe Konflikt
zwischen einer Koordinate und dem Impuls längs dieser Koordinate, der hinter der Unschärferelation
aus Abschnitt~\ref{sec-ch14-uncertainty} steht.
```
Proposed:
```tex
Derselbe Konflikt
zwischen einer Koordinate und dem Impuls längs dieser Koordinate steht hinter der Unschärferelation
aus Abschnitt~\ref{sec-ch14-uncertainty}.
```
Reason: "der" can point to "Konflikt" or to "dem Impuls" (pronoun); the main clause removes it.

**F66** · Where: ch16_02.tex:247–248 · Severity: suggestion · Pattern: B
Now:
```tex
Mit dem Kommutator aus diesem Abschnitt,
$[\hat{A},\hat{B}]=\hat{A}\hat{B}-\hat{B}\hat{A}$, zeigt
```
Proposed:
```tex
Mit dem Kommutator
$[\hat{A},\hat{B}]=\hat{A}\hat{B}-\hat{B}\hat{A}$ aus diesem Abschnitt zeigt
```
Reason: the formula names "dem Kommutator" (§3c).

**F67** · Where: ch16_02.tex:271–274 · Severity: suggestion · Pattern: C
Now:
```tex
Die Ableitung $\partial/\partial z$, auf $z\,\partial f/\partial x$ angewandt, braucht die
Produktregel (Abschnitt~\ref{sec-ch00-calculus}) und ergibt
$\partial f/\partial x+z\,\partial^2f/\partial z\,\partial x$; auf $x\,\partial f/\partial z$
angewandt, behandelt sie $x$ als Konstante.
```
Proposed:
```tex
Wirkt die Ableitung $\partial/\partial z$ auf $z\,\partial f/\partial x$, so braucht sie die
Produktregel (Abschnitt~\ref{sec-ch00-calculus}) und ergibt
$\partial f/\partial x+z\,\partial^2f/\partial z\,\partial x$; wirkt sie auf $x\,\partial f/\partial z$,
so behandelt sie $x$ als Konstante.
```
Reason: participle insertions with formulas between subject and verb, twice.

**F68** · Where: ch16_02.tex:310–311 · Severity: suggestion · Pattern: B
Now:
```tex
weil jeder Operator die Einheit von $\hbar$ trägt,
Joulesekunden;
```
Proposed:
```tex
weil jeder Operator die Einheit von $\hbar$ trägt
(Joulesekunden);
```
Reason: the unit trails after the verb.

**F69** · Where: ch16_02.tex:320 · Severity: suggestion · Pattern: C
Now:
```tex
Operatoren, und der Kommutator ergäbe, auf ihn angewandt, null, wie im Argument
```
Proposed:
```tex
Operatoren. Auf diesen Zustand angewandt, ergäbe der Kommutator null, wie im Argument
```
Reason: "ergäbe, auf ihn angewandt, null": the insertion splits verb and object, and "ihn" sits far from "Zustand".

**F70** · Where: ch16_02.tex:335–336 · Severity: should-fix · Pattern: E
Now:
```tex
eine echte multipliziert sie mit einer Funktion des Abstands vom Ursprung, auf die die
Operatoren aus Gl.~\ref{eq-ch16-ang-ops} nicht wirken.)
```
Proposed:
```tex
eine echte Wellenfunktion ist das Produkt von $x+\mathrm{i}y$ mit einer Funktion des Abstands vom Ursprung,
und auf diesen zweiten Faktor wirken die Operatoren aus Gl.~\ref{eq-ch16-ang-ops} nicht.)
```
Reason: "eine echte multipliziert sie": both feminine, so it can read as the given function multiplying the real one; in a plain rewrite "auf die" could then point to either function (pronoun).

**F71** · Where: ch16_02.tex:337 · Severity: suggestion · Pattern: E
Now:
```tex
lautet die Funktion $r(\cos\varphi+\mathrm{i}\sin\varphi)=r\,\mathrm{e}^{\mathrm{i}\varphi}$, nach der Eulerschen Formel (Abschnitt~\ref{sec-ch14-schrodinger});
```
Proposed:
```tex
lautet die Funktion $r(\cos\varphi+\mathrm{i}\sin\varphi)$, nach der Eulerschen Formel (Abschnitt~\ref{sec-ch14-schrodinger}) also $r\,\mathrm{e}^{\mathrm{i}\varphi}$;
```
Reason: the source of the second form trails after the whole equation.

**F72** · Where: ch16_02.tex:350–351 · Severity: should-fix · Pattern: B
Now:
```tex
weil der Operator für sein Quadrat,
$\hat{L}^2=\hat{L}_x^2+\hat{L}_y^2+\hat{L}_z^2$, mit jeder Komponente kommutiert,
```
Proposed:
```tex
weil der Operator
$\hat{L}^2=\hat{L}_x^2+\hat{L}_y^2+\hat{L}_z^2$ für das Quadrat des Betrags mit jeder Komponente kommutiert,
```
Reason: the formula names "der Operator", not "sein Quadrat" (P4); "des Betrags" replaces "sein", which next to "Operator" would be ambiguous.

**F73** · Where: ch16_02.tex:362 · Severity: should-fix · Pattern: B
Now:
```tex
legt den Betrag fest, $L=[l(l+1)]^{1/2}\hbar$, und für jedes $l$
```
Proposed:
```tex
legt den Betrag $L=[l(l+1)]^{1/2}\hbar$ fest, und für jedes $l$
```
Reason: §3c exactly: the formula identifies "den Betrag" but stands after the verb particle.

**F74** · Where: ch16_02.tex:366–367 · Severity: suggestion · Pattern: D
Now:
```tex
Verglichen mit dem Ring aus Abschnitt~\ref{sec-ch16-ring} fügen diese Werte eine Obergrenze für die
Komponente hinzu.
```
Proposed:
```tex
Gegenüber dem Ring aus Abschnitt~\ref{sec-ch16-ring} kommt mit diesen Werten eine Obergrenze für die
Komponente hinzu.
```
Reason: "Verglichen mit" (role file) and "Werte fügen … hinzu" render "Compared with …, these values add".

**F75** · Where: ch16_02.tex:369 · Severity: suggestion · Pattern: B
Now:
```tex
Selbst die größte Komponente, $l\hbar$, bleibt
```
Proposed:
```tex
Selbst die größte Komponente $l\hbar$ bleibt
```
Reason: formula at its noun without commas.

**F76** · Where: ch16_02.tex:374 · Severity: suggestion · Pattern: A
Now:
```tex
$-\hbar$ sein kann, und welche Achse wir auch wählen, sie wird zur $z$-Achse von
```
Proposed:
```tex
$-\hbar$ sein kann. Welche Achse wir auch wählen, sie wird zur $z$-Achse von
```
Reason: the concessive clause is a new thought, not part of the "während" contrast.

**F77** · Where: ch16_02.tex:395 · Severity: suggestion · Pattern: B
Now:
```tex
die Summe ihrer Quadrate scharf ist, $L^2-L_z^2=[l(l+1)-m_l^2]\hbar^2$.
```
Proposed:
```tex
die Summe $L^2-L_z^2=[l(l+1)-m_l^2]\hbar^2$ ihrer Quadrate scharf ist.
```
Reason: the formula names "die Summe" and trails after the verb (§3c).

**F78** · Where: ch16_02.tex:398 · Severity: suggestion · Pattern: C
Now:
```tex
In einem Zustand mit scharfem $L_z$ gemessen, ergibt sich die Komponente $L_x$
```
Proposed:
```tex
Misst man $L_x$ in einem Zustand mit scharfem $L_z$, so ergibt sich die Komponente
```
Reason: the fronted participle "gemessen" has no subject of its own until the clause ends.

**F79** · Where: ch16_02.tex:462–464 · Severity: should-fix · Pattern: E
Now:
```tex
größte Komponente, $\val{s162-big-l}\hbar$. Ein großer Drehimpuls kann daher fast längs der Achse
zeigen, wie ein klassischer, und genau das lässt das Korrespondenzprinzip aus
Abschnitt~\ref{sec-ch15-box} erwarten.
```
Proposed:
```tex
größte Komponente $\val{s162-big-l}\hbar$. Ein großer Drehimpuls kann daher wie ein klassischer fast längs der Achse
zeigen; genau das erwarten wir nach dem Korrespondenzprinzip aus
Abschnitt~\ref{sec-ch15-box}.
```
Reason: "genau das lässt das Korrespondenzprinzip erwarten": two neuters, subject and object not marked; "wie ein klassischer" trails.

**F80** · Where: ch16_02.tex:472–473 · Severity: suggestion · Pattern: B
Now:
```tex
längs $z$ hätte $L_x=L_y=0$, zwei scharfe Werte zusammen mit einem scharfen $L_z$, und
Gl.~\ref{eq-ch16-ang-comm} verbietet das.
```
Proposed:
```tex
längs $z$ hätte $L_x=L_y=0$, also zwei scharfe Werte zusammen mit einem scharfen $L_z$.
Gl.~\ref{eq-ch16-ang-comm} verbietet das.
```
Reason: apposition, then ", und" with a new subject.

### ch16_02_practice.tex

**F81** · Where: ch16_02_practice.tex:19–21 · Severity: should-fix · Pattern: B
Now:
```tex
Masse $m$ behandelt, das sich auf einem Kreis mit dem Radius $r$ in der $xy$-Ebene mit der
Winkelgeschwindigkeit $\omega$ bewegt, von positivem $z$ aus gesehen gegen den Uhrzeigersinn, wie
bei der klassischen Rotation, die Abschnitt~\ref{sec-ch16-ring} in Erinnerung ruft.
```
Proposed:
```tex
Masse $m$ behandelt, das sich mit der Winkelgeschwindigkeit $\omega$ auf einem Kreis mit dem Radius $r$ in der $xy$-Ebene
bewegt, und zwar von positivem $z$ aus gesehen gegen den Uhrzeigersinn. Das entspricht
der klassischen Rotation, an die Abschnitt~\ref{sec-ch16-ring} erinnert.
```
Reason: two tails after the verb; "die Abschnitt 16.1 in Erinnerung ruft" can also read as the rotation recalling the section (pronoun).

**F82** · Where: ch16_02_practice.tex:66–67 · Severity: suggestion · Pattern: B
Now:
```tex
denselben Operator mit einer gewöhnlichen
Ableitung schreiben konnte, Gl.~\ref{eq-ch16-rin-lzop}.
```
Proposed:
```tex
denselben Operator (Gl.~\ref{eq-ch16-rin-lzop}) mit einer gewöhnlichen
Ableitung schreiben konnte.
```
Reason: the reference names the operator but trails after the verb (§3c).

### ch16_02_solutions.tex

**F83** · Where: ch16_02_solutions.tex:15–18 · Severity: should-fix · Pattern: B
Now:
```tex
Damit ist
$\cos\theta=\val{s162-p1-dot}/\val{s162-p1-ab}=\val{s162-p1-cos}$, $\theta=\SI{\val{s162-p1-th}}{\degree}$,
der Bindungswinkel des ebenen Moleküls, $\sin\theta=\val{s162-p1-sin}$ und
$ab\sin\theta=\val{s162-p1-ab}\times\val{s162-p1-sin}$ ${}=\val{s162-p1-chk}$, dieselbe Länge.
```
Proposed:
```tex
Damit ist
$\cos\theta=\val{s162-p1-dot}/\val{s162-p1-ab}=\val{s162-p1-cos}$ und $\theta=\SI{\val{s162-p1-th}}{\degree}$;
das ist der Bindungswinkel des ebenen Moleküls. Mit $\sin\theta=\val{s162-p1-sin}$ ergibt sich
$ab\sin\theta=\val{s162-p1-ab}\times\val{s162-p1-sin}$ ${}=\val{s162-p1-chk}$, dieselbe Länge.
```
Reason: four equations and an apposition in one list; the bond angle, the point of (b), drowns in it.

**F84** · Where: ch16_02_solutions.tex:53–54 · Severity: suggestion · Pattern: D
Now:
```tex
In $L_z=m_l\hbar$ sind die beiden Umlaufsinne daher die positiven und die negativen Werte
von $m_l$.
```
Proposed:
```tex
In $L_z=m_l\hbar$ entsprechen die beiden Umlaufsinne daher den positiven und den negativen Werten
von $m_l$.
```
Reason: "die Umlaufsinne sind die Werte" renders "are the positive and negative values".

**F85** · Where: ch16_02_solutions.tex:72–73 · Severity: suggestion · Pattern: D
Now:
```tex
bei atomaren Größen und Geschwindigkeiten landet in der Nähe von $\hbar$, und deshalb kommt es dort
auf die Quantenregeln an; die erlaubten Beträge
```
Proposed:
```tex
bei atomaren Größen und Geschwindigkeiten liegt in der Nähe von $\hbar$, und deshalb kommt es dort
auf die Quantenregeln an. Die erlaubten Beträge
```
Reason: "landet" renders "lands"; the list of allowed values starts a new thought.

**F86** · Where: ch16_02_solutions.tex:97 · Severity: suggestion · Pattern: D
Now:
```tex
Dieselbe Funktion ergibt unter $\hat{L}_z$ den Ausdruck
```
Proposed:
```tex
Wendet man $\hat{L}_z$ auf dieselbe Funktion an, so ergibt sich der Ausdruck
```
Reason: "ergibt unter $\hat{L}_z$" renders "gives under".

**F87** · Where: ch16_02_solutions.tex:113–114 · Severity: suggestion · Pattern: C
Now:
```tex
(a) Der Schritt $x\to y$, $y\to z$, $z\to x$, angewandt auf
$\hat{L}_x=-\mathrm{i}\hbar(y\,\partial/\partial z-z\,\partial/\partial y)$, ergibt
```
Proposed:
```tex
(a) Wenden wir den Schritt $x\to y$, $y\to z$, $z\to x$ auf
$\hat{L}_x=-\mathrm{i}\hbar(y\,\partial/\partial z-z\,\partial/\partial y)$ an, so ergibt sich
```
Reason: a formula-laden participle insertion between subject and verb.

**F88** · Where: ch16_02_solutions.tex:147–148 · Severity: should-fix · Pattern: E
Now:
```tex
der aus Gl.~\ref{eq-ch16-rin-lzop}, dessen Eigenwerte $m_l\hbar$ Abschnitt~\ref{sec-ch16-ring}
gefunden hat.
```
Proposed:
```tex
der aus Gl.~\ref{eq-ch16-rin-lzop}. Seine Eigenwerte $m_l\hbar$ wurden in Abschnitt~\ref{sec-ch16-ring}
gefunden.
```
Reason: object, formula and a subject without article in a row ("$m_l\hbar$ Abschnitt 16.1 gefunden hat"); §3a.

### ch16_03.tex

**F89** · Where: ch16_03.tex:17–18 · Severity: should-fix · Pattern: B
Now:
```tex
gesehen, überstreicht die Richtung seiner Bindung eine Kugeloberfläche, und dieselben Energien, mit
dem Trägheitsmoment des Moleküls, ergeben seine Rotationsniveaus.
```
Proposed:
```tex
gesehen, überstreicht die Richtung seiner Bindung eine Kugeloberfläche. Seine Rotationsniveaus folgen
aus denselben Energien, wenn man das Trägheitsmoment des Moleküls einsetzt.
```
Reason: the condition sits in commas between subject and verb; "Energien … ergeben … Rotationsniveaus" (both plural) also leaves subject and object unmarked.

**F90** · Where: ch16_03.tex:18–20 · Severity: should-fix · Pattern: C
Now:
```tex
Beim Kohlenstoffmonoxid stimmt die
erste Stufe dieser Leiter, aus der Bindungslänge und den Massen der beiden Atome berechnet, bis auf
\val{s163-ip-pct}\,\% mit der im Labor gemessenen Frequenz einer Linie überein,
```
Proposed:
```tex
Für Kohlenstoffmonoxid lässt sich die
erste Stufe dieser Leiter aus der Bindungslänge und den Massen der beiden Atome berechnen. Das Ergebnis stimmt bis auf
\val{s163-ip-pct}\,\% mit der im Labor gemessenen Frequenz einer Linie überein,
```
Reason: "stimmt … überein" brackets a participle insertion and 20 more words (stil_de §3, Satzklammer).

**F91** · Where: ch16_03.tex:28–29 · Severity: suggestion · Pattern: B
Now:
```tex
liefern diese drei Zahlen, den
Abstand $r$ vom Mittelpunkt und die beiden Winkel $\theta$ und $\varphi$.
```
Proposed:
```tex
liefern diese drei Zahlen: den
Abstand $r$ vom Mittelpunkt und die beiden Winkel $\theta$ und $\varphi$.
```
Reason: the list after the verb reads as the answer only with a colon.

**F92** · Where: ch16_03.tex:64–65 · Severity: should-fix · Pattern: D
Now:
```tex
diese Änderungen überstreichen, hat Kanten dieser drei Längen, und es als Quader zu behandeln, wird
exakt, wenn die Änderungen gegen null gehen.
```
Proposed:
```tex
diese Änderungen überstreichen, hat Kanten dieser drei Längen. Behandeln wir es als Quader, so wird diese Näherung
exakt, wenn die Änderungen gegen null gehen.
```
Reason: an infinitive as subject of "wird exakt" renders "treating it as a box becomes exact".

**F93** · Where: ch16_03.tex:69–70 · Severity: suggestion · Pattern: B
Now:
```tex
in Kugelkoordinaten, und auf einer Kugel mit dem Radius eins hat ein
Flächenstück den Inhalt $\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$, das Flächenelement.
```
Proposed:
```tex
in Kugelkoordinaten. Auf einer Kugel mit dem Radius eins hat ein
Flächenstück den Inhalt $\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$; das ist das Flächenelement.
```
Reason: ", und" chain ending on a trailing apposition.

**F94** · Where: ch16_03.tex:90–92 · Severity: should-fix · Pattern: B
Now:
```tex
Betrachten wir ein Teilchen der Masse $m$, das in festem Abstand $r$ von einem Mittelpunkt gehalten
wird, sich sonst aber frei auf der Kugeloberfläche bewegen kann, das \term{Teilchen auf einer
Kugel}.
```
Proposed:
```tex
Betrachten wir das \term{Teilchen auf einer
Kugel}: ein Teilchen der Masse $m$, das in festem Abstand $r$ von einem Mittelpunkt gehalten
wird, sich sonst aber frei auf der Kugeloberfläche bewegen kann.
```
Reason: the defined term trails after two relative clauses; "das" before it first reads as a third relative pronoun.

**F95** · Where: ch16_03.tex:102 · Severity: suggestion · Pattern: D
Now:
```tex
In den beiden Winkeln geschrieben, lautet der Operator
```
Proposed:
```tex
Durch die beiden Winkel ausgedrückt, lautet der Operator
```
Reason: "in den Winkeln geschrieben" renders "written in the two angles".

**F96** · Where: ch16_03.tex:119–120 · Severity: should-fix · Pattern: B
Now:
```tex
heißen \term{Kugelflächenfunktionen} (engl. \engl{\textit{spherical harmonics}}),
$Y_l^{m_l}(\theta,\varphi)$, und zu ihnen gehören
```
Proposed:
```tex
heißen \term{Kugelflächenfunktionen} $Y_l^{m_l}(\theta,\varphi)$ (engl. \engl{\textit{spherical harmonics}}).
Zu ihnen gehören
```
Reason: the symbol trails after the English gloss, then ", und" starts a 30-word second statement.

**F97** · Where: ch16_03.tex:138–140 · Severity: suggestion · Pattern: G
Now:
```tex
den
Drehimpuls von einem Kegel des Vektormodells aus Abschnitt~\ref{sec-ch16-angmom} auf einen anderen
derselben Länge zu kippen, kann die Energie also nicht ändern.
```
Proposed:
```tex
kippen
wir den Drehimpuls von einem Kegel des Vektormodells aus Abschnitt~\ref{sec-ch16-angmom} auf einen anderen
derselben Länge, so kann sich die Energie also nicht ändern.
```
Reason: a 17-word infinitive as subject; the verb comes last.

**F98** · Where: ch16_03.tex:141–142 · Severity: suggestion · Pattern: B
Now:
```tex
werden die Abstände zwischen benachbarten Niveaus,
$E_{l+1}-E_l=(l+1)\hbar^2/I$, die Leiter hinauf größer.
```
Proposed:
```tex
werden die Abstände
$E_{l+1}-E_l=(l+1)\hbar^2/I$ zwischen benachbarten Niveaus die Leiter hinauf größer.
```
Reason: the formula names "die Abstände", not "Niveaus" (§3c).

**F99** · Where: ch16_03.tex:144 · Severity: should-fix · Pattern: B
Now:
```tex
Allein das Trägheitsmoment legt die Größe all dieser Stufen fest, über den Faktor $\hbar^2/(2I)$.
```
Proposed:
```tex
Über den Faktor $\hbar^2/(2I)$ legt allein das Trägheitsmoment die Größe all dieser Stufen fest.
```
Reason: the means trails after the verb particle "fest".

**F100** · Where: ch16_03.tex:147 · Severity: suggestion · Pattern: B
Now:
```tex
und die erste Stufe, $2\hbar^2/(2I)$, beträgt
```
Proposed:
```tex
und die erste Stufe $2\hbar^2/(2I)$ beträgt
```
Reason: formula at its noun without commas.

**F101** · Where: ch16_03.tex:150 · Severity: suggestion · Pattern: B
Now:
```tex
und seine erste Stufe entsprechend kleiner, einige Millielektronenvolt
```
Proposed:
```tex
und seine erste Stufe ist entsprechend kleiner: einige Millielektronenvolt
```
Reason: the elided verb and the trailing apposition leave the value without a place.

**F102** · Where: ch16_03.tex:172 · Severity: suggestion · Pattern: D
Now:
```tex
Dieselbe Prüfung für $l=2$ ist \ref{chl-ch16-rot-ltwo}.
```
Proposed:
```tex
Dieselbe Prüfung für $l=2$ verlangt \ref{chl-ch16-rot-ltwo}.
```
Reason: "Die Prüfung ist V16.x" renders "is Challenge C16.x".

**F103** · Where: ch16_03.tex:194 · Severity: suggestion · Pattern: C
Now:
```tex
Dichte in einer Ebene, die die Achse enthält.
```
Proposed:
```tex
Dichte in einer Ebene durch die Achse.
```
Reason: "die die" with two feminine singulars (P3).

**F104** · Where: ch16_03.tex:201–202 · Severity: suggestion · Pattern: C
Now:
```tex
gezeichnet in einer Ebene, die die
  senkrechte $z$-Achse enthält;
```
Proposed:
```tex
gezeichnet in einer Ebene durch die
  senkrechte $z$-Achse;
```
Reason: as F103.

**F105** · Where: ch16_03.tex:212–213 · Severity: should-fix · Pattern: C
Now:
```tex
die Wellenfunktion null ist, ist ein \term{Winkelknoten}, ein Knoten im Sinn von
Abschnitt~\ref{sec-ch15-box}, der von der Richtung statt vom Abstand abhängt.
```
Proposed:
```tex
die Wellenfunktion null ist, ist ein \term{Winkelknoten}. Er ist ein Knoten im Sinn von
Abschnitt~\ref{sec-ch15-box}, hängt aber von der Richtung statt vom Abstand ab.
```
Reason: trailing apposition whose "der" can point to "Knoten", "Sinn" or "Abschnitt" (pronoun).

**F106** · Where: ch16_03.tex:225 · Severity: suggestion · Pattern: C
Now:
```tex
Sie öffnen sich unter
```
Proposed:
```tex
Die Knotenkegel öffnen sich unter
```
Reason: "Sie" can point to the cones or to the lobes of the sentence before (pronoun).

**F107** · Where: ch16_03.tex:232 · Severity: suggestion · Pattern: B
Now:
```tex
$Y_l^{m_l}$ genau $l-|m_l|$ Winkelknoten, Ebenen oder Kegel durch den Mittelpunkt, und eine
```
Proposed:
```tex
$Y_l^{m_l}$ genau $l-|m_l|$ Winkelknoten (Ebenen oder Kegel durch den Mittelpunkt), und eine
```
Reason: the apposition reads as two more counted items before ", und".

**F108** · Where: ch16_03.tex:245 · Severity: suggestion · Pattern: A
Now:
```tex
mit derselben Energie, aber ohne scharfes $L_z$, und die s-, p- und d-Muster kehren in
```
Proposed:
```tex
mit derselben Energie, aber ohne scharfes $L_z$. Die s-, p- und d-Muster kehren in
```
Reason: the forward reference is a new thought chained with ", und".

**F109** · Where: ch16_03.tex:253–255 · Severity: suggestion · Pattern: B
Now:
```tex
Im Schwerpunkt halten sich die beiden Atome das Gleichgewicht,
$m_1r_1=m_2r_2$, und die beiden Abstände ergeben zusammen die Gleichgewichtsbindungslänge,
$r_1+r_2=r_\mathrm{e}$.
```
Proposed:
```tex
Im Schwerpunkt halten sich die beiden Atome das Gleichgewicht
($m_1r_1=m_2r_2$), und die beiden Abstände ergeben zusammen die Gleichgewichtsbindungslänge
($r_1+r_2=r_\mathrm{e}$).
```
Reason: two formulas trail after their verbs as appositions.

**F110** · Where: ch16_03.tex:272 · Severity: should-fix · Pattern: B
Now:
```tex
Radius $r_\mathrm{e}$, mit derselben reduzierten Masse, die sich bei der Schwingung in
```
Proposed:
```tex
Radius $r_\mathrm{e}$. Es ist dieselbe reduzierte Masse, die sich bei der Schwingung in
```
Reason: the trailing "mit derselben reduzierten Masse, die" reads as a property of the sphere.

**F111** · Where: ch16_03.tex:274–275 · Severity: suggestion · Pattern: B
Now:
```tex
und der Schwerpunkt bewegt sich frei durch den Raum,
eine Translation, die wir beiseitelassen.
```
Proposed:
```tex
und der Schwerpunkt bewegt sich frei durch den Raum;
diese Translation lassen wir beiseite.
```
Reason: ", eine Translation, die" is the trailing apposition the role file names.

**F112** · Where: ch16_03.tex:278–279 · Severity: suggestion · Pattern: B
Now:
```tex
Bei einem Molekül schreibt man die Quantenzahl $l$ als $J$, die
\term{Rotationsquantenzahl}, und $m_l$ als $m_J$.
```
Proposed:
```tex
Bei einem Molekül schreibt man die Quantenzahl $l$ als $J$ und $m_l$ als $m_J$; dabei heißt $J$ die
\term{Rotationsquantenzahl}.
```
Reason: the defined term interrupts the parallel "l als J … m_l als m_J".

**F113** · Where: ch16_03.tex:305–306 · Severity: suggestion · Pattern: E
Now:
```tex
Berechnen Sie, mit dem Molekül als starrem
Rotor, die Energie,
```
Proposed:
```tex
Behandeln Sie das Molekül als starren
Rotor, und berechnen Sie die Energie,
```
Reason: the inserted premise splits "Berechnen Sie … die Energie" in a 45-word task.

**F114** · Where: ch16_03.tex:315–316 · Severity: suggestion · Pattern: B
Now:
```tex
ergibt das Produkt der Massen geteilt durch ihre Summe,
$\val{s163-ex-mh}\times\val{s163-ex-mcl}/\val{s163-ex-msum}$, die reduzierte Masse
```
Proposed:
```tex
ergibt das Produkt der Massen geteilt durch ihre Summe
($\val{s163-ex-mh}\times\val{s163-ex-mcl}/\val{s163-ex-msum}$) die reduzierte Masse
```
Reason: the calculation in commas makes the reader take it for the object of "ergibt".

**F115** · Where: ch16_03.tex:345 · Severity: should-fix · Pattern: D
Now:
```tex
verteilen HCl daher über viele Rotationsniveaus, anders als über die Schwingungsniveaus
```
Proposed:
```tex
verteilen HCl daher über viele Rotationsniveaus, aber nicht über die Schwingungsniveaus
```
Reason: "anders als über" renders "unlike the vibrational levels" and is not German.

**F116** · Where: ch16_03.tex:351 · Severity: suggestion · Pattern: C
Now:
```tex
Die Elektronen, die die Atome zusammenhalten, sehen dieselben Kernladungen;
```
Proposed:
```tex
Die Elektronen, von denen die Atome zusammengehalten werden, sehen dieselben Kernladungen;
```
Reason: "die die" with two plurals, subject and object not marked (P3, pronoun).

**F117** · Where: ch16_03.tex:353–355 · Severity: should-fix · Pattern: B
Now:
```tex
Bestimmen Sie mit der reduzierten Masse
$\mu=\val{s163-yt-muu}\ \mathrm{u}$, dem Wert, der in \ref{prc-ch15-osc-isotope} für seine
Schwingung gefunden wurde, die erste Rotationsstufe von DCl als Frequenz.
```
Proposed:
```tex
In \ref{prc-ch15-osc-isotope} wurde für die Schwingung von DCl die reduzierte Masse
$\mu=\val{s163-yt-muu}\ \mathrm{u}$ gefunden. Bestimmen Sie damit die erste Rotationsstufe von DCl als Frequenz.
```
Reason: an apposition with relative clause separates "Bestimmen Sie" from its object; "seine" precedes DCl.

**F118** · Where: ch16_03.tex:392–395 · Severity: should-fix · Pattern: B
Now:
```tex
Der Grund ist, dass $r_\mathrm{e}$ die Bindungslänge am Boden der
Potentialmulde ist, gefunden durch Extrapolation der Rotationsspektren mehrerer Schwingungszustände
auf diesen Punkt, während die gemessene Linie zum Molekül in seinem tiefsten Schwingungszustand
gehört.
```
Proposed:
```tex
Der Grund ist, dass $r_\mathrm{e}$ die Bindungslänge am Boden der
Potentialmulde ist. Man findet diese Länge, indem man die Rotationsspektren mehrerer Schwingungszustände
auf diesen Punkt extrapoliert; die gemessene Linie gehört dagegen zum Molekül in seinem tiefsten Schwingungszustand.
```
Reason: a nominal participle tail after the verb, then the contrast in a "während" clause; 45 words.

**F119** · Where: ch16_03.tex:396 · Severity: suggestion · Pattern: D
Now:
```tex
erfasst dieser Zustand eine etwas längere mittlere Bindung,
```
Proposed:
```tex
hat das Molekül in diesem Zustand im Mittel eine etwas längere Bindung,
```
Reason: "erfasst" renders "samples".

### ch16_03_practice.tex

**F120** · Where: ch16_03_practice.tex:14–16 · Severity: should-fix · Pattern: E
Now:
```tex
$Y_2^0$ die Wahrscheinlichkeit, es innerhalb der beiden Knotenkegel anzutreffen, aus $|Y_2^0|^2$ und
dem Flächenelement, mit der Substitution $u=\cos\theta$, für die $\mathrm{d}u=-\sin\theta\,\mathrm{d}\theta$
ist, und vergleichen Sie sie mit dem Anteil der Richtungen aus (b).}
```
Proposed:
```tex
$Y_2^0$ aus $|Y_2^0|^2$ und dem Flächenelement die Wahrscheinlichkeit, es innerhalb der beiden
Knotenkegel anzutreffen. Verwenden Sie die Substitution $u=\cos\theta$, für die $\mathrm{d}u=-\sin\theta\,\mathrm{d}\theta$
ist, und vergleichen Sie das Ergebnis mit dem Anteil der Richtungen aus (b).}
```
Reason: source, method and comparison all trail after the infinitive; "sie" then has three candidates.

**F121** · Where: ch16_03_practice.tex:23–24 · Severity: should-fix · Pattern: B
Now:
```tex
Oberfläche einer Kugel mit dem Radius \SI{\val{s163-p3-r}}{\pico\metre}, einer zur
Veranschaulichung gewählten Größe.
```
Proposed:
```tex
Oberfläche einer Kugel mit dem Radius \SI{\val{s163-p3-r}}{\pico\metre}; der Radius ist zur
Veranschaulichung gewählt.
```
Reason: trailing dative apposition after the verb (as F34).

**F122** · Where: ch16_03_practice.tex:25–26 · Severity: suggestion · Pattern: E
Now:
```tex
die Energie des Niveaus mit $l=3$ an, die Zahl der Zustände, die es sich teilen, und ihre Werte von
$m_l$.
```
Proposed:
```tex
die Energie des Niveaus mit $l=3$, die Zahl der Zustände, die es sich teilen, und ihre Werte von
$m_l$ an.
```
Reason: two of three objects trail after the verb particle "an".

**F123** · Where: ch16_03_practice.tex:44 · Severity: suggestion · Pattern: B
Now:
```tex
Verhältnis ihrer Trägheitsmomente, mit derselben Bindungslänge für beide.
```
Proposed:
```tex
Verhältnis ihrer Trägheitsmomente; nehmen Sie für beide dieselbe Bindungslänge an.
```
Reason: the assumption trails after the objects as a "mit" tail.

**F124** · Where: ch16_03_practice.tex:54 · Severity: suggestion · Pattern: B
Now:
```tex
$\hat{L}^2$, Gl.~\ref{eq-ch16-rot-l2}, mit dem Eigenwert $6\hbar^2$ ist
```
Proposed:
```tex
$\hat{L}^2$ (Gl.~\ref{eq-ch16-rot-l2}) mit dem Eigenwert $6\hbar^2$ ist
```
Reason: the comma apposition separates "Eigenfunktion von $\hat{L}^2$" from "mit dem Eigenwert".

**F125** · Where: ch16_03_practice.tex:61 · Severity: suggestion · Pattern: E
Now:
```tex
p-Zuständen aus, mit je einem Teilchen in jedem der drei Zustände mit $l=1$?}
```
Proposed:
```tex
p-Zuständen mit je einem Teilchen in jedem der drei Zustände mit $l=1$ aus?}
```
Reason: the definition of the set trails after the verb particle.

**F126** · Where: ch16_03_practice.tex:62–63 · Severity: suggestion · Pattern: E
Now:
```tex
Klassisch hat ein rotierendes Molekül mit der
Rotationsenergie $E$ den Drehimpuls $L=(2IE)^{1/2}$, nach $E=L^2/(2I)$.
```
Proposed:
```tex
Nach $E=L^2/(2I)$ hat ein rotierendes Molekül mit der
Rotationsenergie $E$ klassisch den Drehimpuls $L=(2IE)^{1/2}$.
```
Reason: the known relation belongs first, the new one last.

**F127** · Where: ch16_03_practice.tex:67–68 · Severity: should-fix · Pattern: B
Now:
```tex
Molekül das $J$, dessen quantenmechanischer Betrag des Drehimpulses, $[J(J+1)]^{1/2}\hbar$
(Abschnitt~\ref{sec-ch16-angmom}), dem klassischen Wert am nächsten liegt.
```
Proposed:
```tex
Molekül das $J$, bei dem der quantenmechanische Betrag $[J(J+1)]^{1/2}\hbar$ des Drehimpulses
(Abschnitt~\ref{sec-ch16-angmom}) dem klassischen Wert am nächsten liegt.
```
Reason: "dessen … Betrag des Drehimpulses" doubles the genitive, and the formula apposition sits inside the relative clause.

### ch16_03_solutions.tex

**F128** · Where: ch16_03_solutions.tex:3 · Severity: suggestion · Pattern: B
Now:
```tex
Die Wellenfunktion für $J=0$, $Y_0^0$, ist in jeder Richtung gleich,
```
Proposed:
```tex
Die Wellenfunktion $Y_0^0$ für $J=0$ ist in jeder Richtung gleich,
```
Reason: two formulas side by side with only a comma (§3a); the symbol belongs at its noun.

**F129** · Where: ch16_03_solutions.tex:21 · Severity: should-fix · Pattern: E
Now:
```tex
reicht die obere Kappe, von $\theta=0$ bis $\theta_0$, von $u=1$ bis $u=\val{s163-p1-cos}$.
```
Proposed:
```tex
reicht die obere Kappe ($\theta=0$ bis $\theta_0$) von $u=1$ bis $u=\val{s163-p1-cos}$.
```
Reason: two "von … bis" in a row; the reader cannot tell which range the verb takes.

**F130** · Where: ch16_03_solutions.tex:95 · Severity: suggestion · Pattern: B
Now:
```tex
ihre Summe, $\val{s163-ex-mh}\times\val{s163-p5-m37}/\val{s163-p5-msum}$, den Wert
```
Proposed:
```tex
ihre Summe ($\val{s163-ex-mh}\times\val{s163-p5-m37}/\val{s163-p5-msum}$) den Wert
```
Reason: as F114.

**F131** · Where: ch16_03_solutions.tex:105 · Severity: suggestion · Pattern: D
Now:
```tex
Konstanten und der Faktor in $\theta$ gehen also unverändert durch sie hindurch, und der Operator
```
Proposed:
```tex
Konstanten und der Faktor in $\theta$ bleiben dabei also unverändert, und der Operator
```
Reason: "gehen durch sie hindurch" renders "pass through it".

**F132** · Where: ch16_03_solutions.tex:115 · Severity: suggestion · Pattern: D
Now:
```tex
Vorzeichen von $L_z$, aber nicht die kinetische Energie,
```
Proposed:
```tex
Vorzeichen von $L_z$, ändert aber nicht die kinetische Energie,
```
Reason: the elided verb gives "wechselt … die kinetische Energie", which says something else.

**F133** · Where: ch16_03_solutions.tex:164 · Severity: suggestion · Pattern: B
Now:
```tex
Sie trägt also ihren vollen klassischen Anteil zu $C_{V,\mathrm{m}}$ bei, $R$ für die
```
Proposed:
```tex
Sie trägt also ihren vollen klassischen Anteil zu $C_{V,\mathrm{m}}$ bei: $R$ für die
```
Reason: the value trails after the verb particle; a colon makes it the answer.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 2 | 6 | 8 |
| B trailing appositions, formulas or values misplaced (§3c) | 25 | 38 | 63 |
| C nested relatives, "die die", participle chains, ambiguous pronouns | 11 | 13 | 24 |
| D calques | 4 | 16 | 20 |
| E English information order | 9 | 6 | 15 |
| F same stem twice | 0 | 2 | 2 |
| G nominal style | 0 | 1 | 1 |
| **Total** | **51** | **82** | **133** |

Paragraphs: 184 units (prose blocks of the three sections and the opener, captions, boxes, and each practice item
and solution counted once; counted by script, as for Chapter 10). 49 contain at least one should-fix: **26.6 %**.
With suggestions, 104 units (56.5 %) carry a flag.

Pronoun flags: 17 flags (F6, F18, F23, F27, F29, F30, F45, F46, F48, F49, F65, F70, F79, F81, F105, F106, F116;
13 of them should-fix) fix a pronoun in the current text that can point to two nouns or be read as subject or
object. Every proposal was checked against the same rule.

Not flagged on purpose: most ", Gl.~X," appositions after a noun (usual in German textbooks; flagged only where the
verb is left alone after them, F39, F124); relative pronouns whose role the verb number settles (16.1 "die Banden,
die Benzol … zeigt"); the long but clear derivation in 16.2; locked terms ("periodische Randbedingung",
"Kugelflächenfunktionen", "starrer Rotor", "Richtungsquantelung"); the book's "wir"/"Sie" register; the
alternative texts and long descriptions inside `\figimage` (strings of the compute script).

## Verdict

Chapter 16 is correct, terminologically clean German, and its physics reads clearly. To a German professor of
physical chemistry it still reads like a careful translation in about one paragraph in four, more often than
Chapter 10: the chapter carries many formulas, and the dominant fault is again an English trailing apposition, a
formula or value after the verb or after the wrong noun (§3c, P4), nearly half the flags. Ambiguous relative pronouns
and "die die" follow (OS's pilot lesson), then calques of short English verbs ("im Winkel schreiben", "addieren ihre
Trägheitsmomente", "landet", "erfasst"). The stiffness clusters in the prose of 16.1, the cross-product passages of
16.2 and the practice statements; the derivation of the commutator, the quick examples and most solutions read
naturally.

## For OS

None whose meaning I could not confirm: every proposal was checked against `book/src/ch16_*.tex` and keeps all
statements, conditions, signs and numbers. Four rewrites add a connective that the English carries by word order:
"und zwar" (F1, F81), "dabei" (F44) and "diese Näherung" (F92, for the box approximation the English calls exact
in the limit). F70 rewords "a real one multiplies it by" as "ist das Produkt von $x+\mathrm{i}y$ mit"; same
statement, no pronoun.
