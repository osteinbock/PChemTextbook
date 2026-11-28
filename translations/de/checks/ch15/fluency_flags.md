# Fluency flags, Chapter 15 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md` (sections A, D, G, H, I), CLAUDE.md rules 1–3; OS's judgment of the
  Chapter 10 pilot (`translations/de/checks/ch10/fluency_sample_os.md`); format after `checks/ch10/fluency_flags.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch15_opener.tex`,
  `ch15_01.tex` … `ch15_03.tex`, `ch15_01_practice.tex` … `ch15_03_practice.tex`, `ch15_01_solutions.tex` …
  `ch15_03_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\label`, `\term` and math is kept; no number is typed. No proposal leaves a relative pronoun that can point to two
  nouns or be read as subject or object (role file 0.2); where a **Now** has such a pronoun, the flag says so.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, "die die", ambiguous relative pronouns, participle chains; (D) calques;
  (E) English information order; (F) the same stem or word twice; (G) nominal style.
- The opener (`ch15_opener.tex`) reads well; no flag.

## Flags

### ch15_01.tex

**F1** · Where: ch15_01.tex:6–7 · Severity: suggestion · Pattern: B
Now:
```tex
Welle mit einer ganzen Zahl halber Wellenlängen sein; daher ist seine Energie gestuft, $n^2h^2/(8mL^2)$,
und sinkt nie auf null.}
```
Proposed:
```tex
Welle mit einer ganzen Zahl halber Wellenlängen sein; daher nimmt seine Energie nur die Stufen
$n^2h^2/(8mL^2)$ an und sinkt nie auf null.}
```
Reason: the formula trails after the predicate "gestuft" as an English apposition (§3c).

**F2** · Where: ch15_01.tex:11–13 · Severity: suggestion · Pattern: E
Now:
```tex
\SI{\val{s151-lam-c7}}{\nano\metre}; zwei zusätzliche Kohlenstoffatome verschieben das absorbierte
Licht also zum Roten hin, um \SI{\val{s151-step-35}}{\nano\metre} und dann um
\SI{\val{s151-step-57}}{\nano\metre}.
```
Proposed:
```tex
\SI{\val{s151-lam-c7}}{\nano\metre}; zwei zusätzliche Kohlenstoffatome verschieben das absorbierte
Licht also um \SI{\val{s151-step-35}}{\nano\metre} und dann um
\SI{\val{s151-step-57}}{\nano\metre} zum Roten hin.
```
Reason: the amounts trail after the verb particle "hin" as an afterthought.

**F3** · Where: ch15_01.tex:27–28 · Severity: should-fix · Pattern: C
Now:
```tex
Seine Wellenfunktion ist eine Welle einer einzigen
Wellenlänge, die ohne Ende weiterläuft, und eine längere Wellenlänge bedeutet eine niedrigere Energie.
```
Proposed:
```tex
Seine Wellenfunktion ist eine ohne Ende weiterlaufende
Welle einer einzigen Wellenlänge. Eine längere Wellenlänge bedeutet eine niedrigere Energie.
```
Reason: "die ohne Ende weiterläuft" attaches grammatically to "Wellenlänge", not to "Welle"; the ", und" adds a separate fact.

**F4** · Where: ch15_01.tex:35–38 · Severity: should-fix · Pattern: A
Now:
```tex
Seine Wände sind eine Idealisierung, denn
keine reale Wand ist unendlich hoch, aber sie beschreiben ein in einem Molekül festgehaltenes Elektron
oder ein in einem Gefäß eingeschlossenes Molekül gut, solange die Wände viel höher sind als die
Energie des Teilchens.
```
Proposed:
```tex
Seine Wände sind eine Idealisierung, denn
keine reale Wand ist unendlich hoch. Dennoch beschreiben solche Wände ein in einem Molekül festgehaltenes
Elektron oder ein in einem Gefäß eingeschlossenes Molekül gut, solange sie viel höher sind als die
Energie des Teilchens.
```
Reason: "denn …, aber sie beschreiben … gut, solange" packs reason, counterpoint and condition into one 45-word sentence.

**F5** · Where: ch15_01.tex:53–54 · Severity: suggestion · Pattern: B
Now:
```tex
ohne Sprung an die Null außerhalb anschließen, also an beiden Wänden auf null fallen, $\psi(0)=0$ und
$\psi(L)=0$.
```
Proposed:
```tex
ohne Sprung an die Null außerhalb anschließen, also an beiden Wänden auf null fallen: $\psi(0)=0$ und
$\psi(L)=0$.
```
Reason: the two conditions trail after the verb as a comma apposition; a colon marks them as the statement.

**F6** · Where: ch15_01.tex:54–55 · Severity: should-fix · Pattern: B
Now:
```tex
Jede dieser Forderungen ist eine \term{Randbedingung}, eine Bedingung, die eine Lösung am
Rand ihres Bereichs erfüllen muss.
```
Proposed:
```tex
Jede dieser Forderungen ist eine \term{Randbedingung}: Eine Lösung muss sie am
Rand ihres Bereichs erfüllen.
```
Reason: ", eine Bedingung, die" is a trailing apposition, and in "die eine Lösung … erfüllen muss" the "die" can be read as subject or object.

**F7** · Where: ch15_01.tex:61–63 · Severity: suggestion · Pattern: A
Now:
```tex
also muss
$\sin kL$ verschwinden, und das geschieht nur, wenn $kL$ ein ganzzahliges Vielfaches von $\pi$ ist,
$kL=n\pi$.
```
Proposed:
```tex
also muss
$\sin kL$ verschwinden. Das geschieht nur, wenn $kL$ ein ganzzahliges Vielfaches von $\pi$ ist
($kL=n\pi$).
```
Reason: ", also …, und das …" chain, closed by a trailing formula.

**F8** · Where: ch15_01.tex:78–80 · Severity: should-fix · Pattern: B
Now:
```tex
Die Wellenfunktion des
Teilchens ist auf dieselbe Weise festgelegt, durch die Forderung, dass sie an Wänden stetig ist,
jenseits derer sie null ist.
```
Proposed:
```tex
Die Wellenfunktion des
Teilchens ist auf dieselbe Weise festgelegt: Sie muss an den Wänden stetig sein, und jenseits der
Wände ist sie null.
```
Reason: the means trails after the verb ("festgelegt, durch die Forderung"), and two clauses stack on "Wänden".

**F9** · Where: ch15_01.tex:85–86 · Severity: suggestion · Pattern: B
Now:
```tex
und im Kasten ist die gesamte Energie
kinetisch, $E=p^2/(2m)$.
```
Proposed:
```tex
und im Kasten ist die gesamte Energie
kinetisch ($E=p^2/(2m)$).
```
Reason: formula as a trailing comma apposition after the predicate (§3c).

**F10** · Where: ch15_01.tex:96–97 · Severity: should-fix · Pattern: A
Now:
```tex
also ist die Gleichung mit $E=\hbar^2n^2\pi^2/(2mL^2)$ erfüllt, und da aus $\hbar=h/(2\pi)$ die
Beziehung $\hbar^2\pi^2=h^2/4$ folgt, ist das Gl.~\ref{eq-ch15-box-energy}.
```
Proposed:
```tex
also ist die Gleichung mit $E=\hbar^2n^2\pi^2/(2mL^2)$ erfüllt. Da aus $\hbar=h/(2\pi)$ die
Beziehung $\hbar^2\pi^2=h^2/4$ folgt, stimmt das mit Gl.~\ref{eq-ch15-box-energy} überein.
```
Reason: "…, also …, und da …, ist das Gl." chains three steps; "ist das Gl." also reads as an article before "Gl.".

**F11** · Where: ch15_01.tex:105–106 · Severity: suggestion · Pattern: A
Now:
```tex
also 1, 4, 9, 16 und
so weiter, und weil $(n+1)^2-n^2=2n+1$ ist, wird der Abstand zwischen Nachbarn nach oben hin größer,
```
Proposed:
```tex
also 1, 4, 9, 16 und
so weiter. Weil $(n+1)^2-n^2=2n+1$ ist, wird der Abstand zwischen Nachbarn nach oben hin größer,
```
Reason: the list and the new argument are joined by ", und weil".

**F12** · Where: ch15_01.tex:110–113 · Severity: suggestion · Pattern: D
Now:
```tex
Die Energien
skalieren mit $1/L^2$, sodass in einem halb so langen Kasten die Niveaus vier Mal so weit
auseinanderliegen, und sie skalieren mit $1/m$, sodass ein leichteres Teilchen im selben Kasten
weiter auseinanderliegende Niveaus hat als ein schwereres.
```
Proposed:
```tex
Die Energien
sind proportional zu $1/L^2$, sodass in einem halb so langen Kasten die Niveaus vier Mal so weit
auseinanderliegen. Außerdem sind sie proportional zu $1/m$, sodass ein leichteres Teilchen im selben
Kasten weiter auseinanderliegende Niveaus hat als ein schwereres.
```
Reason: "skalieren mit" renders "scale as"; two "sodass" clauses in one chain.

**F13** · Where: ch15_01.tex:129–130 · Severity: suggestion · Pattern: B
Now:
```tex
Ein Elektron in einem Kasten von genau \SI{\val{s151-qe-L}}{\nano\metre} Länge, gewählt als Größe
eines kleinen Moleküls, hat die kleinste Energie
```
Proposed:
```tex
Ein Elektron in einem Kasten von genau \SI{\val{s151-qe-L}}{\nano\metre} Länge (gewählt als Größe
eines kleinen Moleküls) hat die kleinste Energie
```
Reason: the participle insertion between subject and verb is an English afterthought; parentheses mark it as one.

**F14** · Where: ch15_01.tex:138–139 · Severity: suggestion · Pattern: B
Now:
```tex
und der erste Abstand,
$E_2-E_1=3E_1=\SI{\val{s151-qe-gap}}{\electronvolt}$, ist noch größer.
```
Proposed:
```tex
und der erste Abstand
$E_2-E_1=3E_1=\SI{\val{s151-qe-gap}}{\electronvolt}$ ist noch größer.
```
Reason: the formula names "der erste Abstand" and stands at it without commas (§3c).

**F15** · Where: ch15_01.tex:147–148 · Severity: suggestion · Pattern: B
Now:
```tex
und die Konstante $A$ folgt aus der Normierung, der Forderung, dass das
Teilchen mit der Wahrscheinlichkeit eins irgendwo im Kasten anzutreffen ist
```
Proposed:
```tex
und die Konstante $A$ folgt aus der Normierung. Diese fordert, dass das
Teilchen mit der Wahrscheinlichkeit eins irgendwo im Kasten anzutreffen ist
```
Reason: "der Normierung, der Forderung, dass" is a trailing apposition in the dative.

**F16** · Where: ch15_01.tex:174–175 · Severity: should-fix · Pattern: D
Now:
```tex
Lässt man die beiden Wände weg, an
denen jedes $\psi_n$ verschwindet, so hat $\psi_n$ im Inneren $n-1$ Knoten.
```
Proposed:
```tex
Zählt man die beiden Wände, an
denen jedes $\psi_n$ verschwindet, nicht mit, so hat $\psi_n$ im Inneren $n-1$ Knoten.
```
Reason: "Lässt man die Wände weg" (from "leaving out") reads as removing the walls, not as not counting them.

**F17** · Where: ch15_01.tex:182–183 · Severity: suggestion · Pattern: D
Now:
```tex
in Einheiten von $h^2/(8mL^2)$, mit jeder Wellenfunktion aus Gl.~\ref{eq-ch15-box-psi} auf
  ihrem eigenen Niveau
```
Proposed:
```tex
in Einheiten von $h^2/(8mL^2)$; jede Wellenfunktion aus Gl.~\ref{eq-ch15-box-psi} ist auf
  ihrem eigenen Niveau gezeichnet
```
Reason: "mit jeder Wellenfunktion … auf ihrem eigenen Niveau" renders "with each wavefunction on its own level".

**F18** · Where: ch15_01.tex:201–202 · Severity: suggestion · Pattern: D
Now:
```tex
Allgemein sind die Zustände mit ungeradem $n$ bezüglich der Mitte des Kastens ihr eigenes
Spiegelbild,
```
Proposed:
```tex
Allgemein sind die Zustände mit ungeradem $n$ spiegelsymmetrisch zur Mitte des
Kastens,
```
Reason: "ihr eigenes Spiegelbild" renders "mirror images of themselves"; German says "spiegelsymmetrisch".

**F19** · Where: ch15_01.tex:205–206 · Severity: suggestion · Pattern: B
Now:
```tex
Wellenfunktionen verschiedener Zustände sind
außerdem orthogonal, $\int_0^L\psi_m\psi_n\,\mathrm{d}x=0$ für $m\neq n$, wie
```
Proposed:
```tex
Wellenfunktionen verschiedener Zustände sind
außerdem orthogonal ($\int_0^L\psi_m\psi_n\,\mathrm{d}x=0$ für $m\neq n$), wie
```
Reason: the defining formula sits between the predicate and the "wie" clause as a comma apposition.

**F20** · Where: ch15_01.tex:213–214 · Severity: suggestion · Pattern: B
Now:
```tex
also ist der
Erwartungswert des Impulses null, $\langle p\rangle=0$.
```
Proposed:
```tex
also ist der
Erwartungswert $\langle p\rangle$ des Impulses null.
```
Reason: OS's P4 case: the symbol names "der Erwartungswert" and belongs right after it.

**F21** · Where: ch15_01.tex:216–217 · Severity: should-fix · Pattern: E
Now:
```tex
Genau dieses mittlere Quadrat legt das De-Broglie-Argument
oben fest.
```
Proposed:
```tex
Das De-Broglie-Argument
oben legt genau dieses mittlere Quadrat fest.
```
Reason: both noun phrases are neuter; with the object first, "dieses mittlere Quadrat" reads as the subject.

**F22** · Where: ch15_01.tex:235–237 · Severity: suggestion · Pattern: C
Now:
```tex
zeigt, warum die Nullpunktsenergie
nicht verschwinden kann, welche Form die Wände oder die Mulde, die das Teilchen festhalten, auch
haben.
```
Proposed:
```tex
zeigt, warum die Nullpunktsenergie
nicht verschwinden kann, gleich welche Form die Wände oder die Mulde haben, in denen das Teilchen
festgehalten wird.
```
Reason: a relative clause nested inside the concessive "welche … auch haben"; "die das Teilchen" can also be read with "die" as object.

**F23** · Where: ch15_01.tex:242–243 · Severity: suggestion · Pattern: B
Now:
```tex
liegt aber um den Faktor $\pi^2$, etwa \val{s151-fp},
darunter.
```
Proposed:
```tex
liegt aber um den Faktor $\pi^2$ (etwa \val{s151-fp})
darunter.
```
Reason: the value in commas splits "um den Faktor … darunter".

**F24** · Where: ch15_01.tex:245–247 · Severity: should-fix · Pattern: B
Now:
```tex
wie schon in
\ref{prc-ch14-unc-electron}; schon die Schranke übersteigt also die thermische Energie, und das $E_1$
des Kastens selbst, um den Faktor $\pi^2$ höher, beträgt \val{s151-qe-ratio}~$k_\mathrm{B}T$.
```
Proposed:
```tex
wie schon in
\ref{prc-ch14-unc-electron}. Bereits die Schranke übersteigt also die thermische Energie, und das um
den Faktor $\pi^2$ höhere $E_1$ des Kastens selbst beträgt \val{s151-qe-ratio}~$k_\mathrm{B}T$.
```
Reason: "schon … schon" in one sentence, and a comparative insertion between subject and verb.

**F25** · Where: ch15_01.tex:260–261 · Severity: suggestion · Pattern: A
Now:
```tex
Abkühlen entzieht Energie, indem es die höheren Niveaus entleert, aber das tiefste kann es nicht
entleeren, und dieses Niveau hat die Energie $E_1$.
```
Proposed:
```tex
Abkühlen entzieht Energie, indem es die höheren Niveaus entleert; das tiefste Niveau mit der Energie
$E_1$ kann es aber nicht entleeren.
```
Reason: ", aber …, und dieses Niveau hat" adds the key value as a third clause.

**F26** · Where: ch15_01.tex:261–262 · Severity: suggestion · Pattern: B
Now:
```tex
behält am
absoluten Nullpunkt \SI{\val{s151-qe-E1}}{\electronvolt}, dieselbe Energie wie bei Raumtemperatur,
```
Proposed:
```tex
behält am
absoluten Nullpunkt \SI{\val{s151-qe-E1}}{\electronvolt}, also dieselbe Energie wie bei Raumtemperatur,
```
Reason: bare accusative apposition after the value; "also" ties it to the verb.

**F27** · Where: ch15_01.tex:273–274 · Severity: suggestion · Pattern: B
Now:
```tex
und ist daher überall darin mit gleicher
Wahrscheinlichkeit anzutreffen, mit der konstanten Wahrscheinlichkeitsdichte $1/L$.
```
Proposed:
```tex
und ist daher überall darin mit gleicher
Wahrscheinlichkeit anzutreffen; ihre Wahrscheinlichkeitsdichte hat den konstanten Wert $1/L$.
```
Reason: the "mit"-tail after the infinitive is an English trailing phrase.

**F28** · Where: ch15_01.tex:277–279 · Severity: should-fix · Pattern: B
Now:
```tex
Bei $n=\val{s151-fig2-n}$, in Abbildung~\ref{fig-ch15-box-classical}b,
schwankt die Dichte in \val{s151-fig2-n} schmalen Bögen zwischen null und $2/L$, und über jedes
Intervall gemittelt, das einige Bögen umfasst, ist sie gleich $1/L$, dem klassischen Wert.
```
Proposed:
```tex
Bei $n=\val{s151-fig2-n}$ (Abbildung~\ref{fig-ch15-box-classical}b)
schwankt die Dichte in \val{s151-fig2-n} schmalen Bögen zwischen null und $2/L$. Gemittelt über jedes
Intervall, das einige Bögen umfasst, ist sie gleich dem klassischen Wert $1/L$.
```
Reason: comma-bracketed figure reference, ", und" chain and a trailing apposition after the value.

**F29** · Where: ch15_01.tex:282–285 · Severity: should-fix · Pattern: A
Now:
```tex
Der erste Term ist der klassische Anteil, und da eine
Differenz zweier Sinuswerte nie größer als 2 ist, weicht das quantenmechanische Ergebnis um höchstens
$1/(n\pi)$ davon ab, das sind \val{s151-dv-1} für $n=1$, aber nur \val{s151-dv-20} für
$n=\val{s151-fig2-n}$.
```
Proposed:
```tex
Der erste Term ist der klassische Anteil. Da eine
Differenz zweier Sinuswerte nie größer als 2 ist, weicht das quantenmechanische Ergebnis um höchstens
$1/(n\pi)$ davon ab: um \val{s151-dv-1} für $n=1$, aber nur um \val{s151-dv-20} für
$n=\val{s151-fig2-n}$.
```
Reason: ", und da …, weicht …, das sind …" runs four clauses into one sentence.

**F30** · Where: ch15_01.tex:285–286 · Severity: suggestion · Pattern: G
Now:
```tex
Jede reale Ortsmessung hat eine endliche Auflösung, und sobald $n$ groß genug
ist, sind die Bögen zu schmal, um von ihr aufgelöst zu werden.
```
Proposed:
```tex
Jede reale Ortsmessung hat eine endliche Auflösung; sobald $n$ groß genug
ist, kann die Messung die schmalen Bögen nicht mehr auflösen.
```
Reason: the passive "um von ihr aufgelöst zu werden" is stiff, and "ihr" can point to the measurement or the resolution.

**F31** · Where: ch15_01.tex:300–301 · Severity: suggestion · Pattern: D
Now:
```tex
Der relative
Abstand benachbarter Niveaus, $(E_{n+1}-E_n)/E_n=(2n+1)/n^2$, fällt ungefähr wie $2/n$,
```
Proposed:
```tex
Der relative
Abstand $(E_{n+1}-E_n)/E_n=(2n+1)/n^2$ benachbarter Niveaus nimmt ungefähr wie $2/n$ ab,
```
Reason: "fällt wie 2/n" renders "falls as 2/n"; the formula belongs at its noun (§3c).

**F32** · Where: ch15_01.tex:303–305 · Severity: should-fix · Pattern: E
Now:
```tex
Dass die Quantenmechanik im Grenzfall großer Quantenzahlen die
Ergebnisse der klassischen Mechanik reproduzieren muss, weil die klassische Mechanik dort
bekanntermaßen gilt, ist das \term{Korrespondenzprinzip}.
```
Proposed:
```tex
Das \term{Korrespondenzprinzip} besagt, dass die Quantenmechanik im Grenzfall großer
Quantenzahlen die Ergebnisse der klassischen Mechanik reproduzieren muss, weil die klassische
Mechanik dort bekanntermaßen gilt.
```
Reason: the main verb comes after a 25-word subject clause (stil_de §3).

**F33** · Where: ch15_01.tex:309–310 · Severity: should-fix · Pattern: B
Now:
```tex
setzen wir ein Stickstoffmolekül in
einen Kasten von genau \SI{\val{s151-n2-L}}{\centi\metre} Breite, eine Größe, die wir wählen.
```
Proposed:
```tex
setzen wir ein Stickstoffmolekül in
einen Kasten, dessen Breite wir zu genau \SI{\val{s151-n2-L}}{\centi\metre} wählen.
```
Reason: ", eine Größe, die" is the trailing apposition the role file names.

**F34** · Where: ch15_01.tex:310–312 · Severity: suggestion · Pattern: B
Now:
```tex
Seine
molare Masse, $M=\SI{\val{s151-n2-M}}{\gram\per\mole}$, ergibt die Masse eines Moleküls,
$m=M/N_\mathrm{A}=\val{s151-n2-m-m}\times10^{\val{s151-n2-m-e}}\ \mathrm{kg}$, und
```
Proposed:
```tex
Seine
molare Masse $M=\SI{\val{s151-n2-M}}{\gram\per\mole}$ ergibt die Masse
$m=M/N_\mathrm{A}=\val{s151-n2-m-m}\times10^{\val{s151-n2-m-e}}\ \mathrm{kg}$ eines Moleküls, und
```
Reason: two formulas in commas; §3c puts each at its noun.

**F35** · Where: ch15_01.tex:315–316 · Severity: suggestion · Pattern: B
Now:
```tex
trägt die Bewegung des Moleküls entlang einer Richtung im Mittel $\tfrac{1}{2}k_\mathrm{B}T$, ein
Drittel der $\tfrac{3}{2}k_\mathrm{B}T$ aus Abschnitt~\ref{sec-ch01-speeds}, also
```
Proposed:
```tex
trägt die Bewegung des Moleküls entlang einer Richtung im Mittel $\tfrac{1}{2}k_\mathrm{B}T$ (ein
Drittel der $\tfrac{3}{2}k_\mathrm{B}T$ aus Abschnitt~\ref{sec-ch01-speeds}), also
```
Reason: two appositions in a row after the value; the explanatory one goes in parentheses.

**F36** · Where: ch15_01.tex:321 · Severity: suggestion · Pattern: D
Now:
```tex
Für alle praktischen Zwecke ist die Translationsenergie eines Gasmoleküls daher kontinuierlich, und
```
Proposed:
```tex
Die Translationsenergie eines Gasmoleküls ist daher praktisch kontinuierlich, und
```
Reason: "für alle praktischen Zwecke" renders "for all practical purposes".

**F37** · Where: ch15_01.tex:357–359 · Severity: suggestion · Pattern: B
Now:
```tex
sodass für jeden Farbstoff der Reihe $L=Nd$ gilt, mit $d$ als Länge einer
Bindung. Für $d$ nehmen wir die Kohlenstoff-Kohlenstoff-Bindung des Benzols,
\SI{\val{s151-d-pm}}{\pico\metre}, als typische Bindung einer konjugierten Kette.
```
Proposed:
```tex
sodass für jeden Farbstoff der Reihe $L=Nd$ gilt; dabei ist $d$ die Länge einer
Bindung. Für $d$ nehmen wir als typische Bindung einer konjugierten Kette die
Kohlenstoff-Kohlenstoff-Bindung des Benzols (\SI{\val{s151-d-pm}}{\pico\metre}).
```
Reason: a "mit"-tail after "gilt" and a value apposition inside the next sentence.

**F38** · Where: ch15_01.tex:378–379 · Severity: suggestion · Pattern: B
Now:
```tex
Der Farbstoff absorbiert Licht, dessen Photonen diese Energie tragen, $h\nu=hc/\lambda=\Delta E$
(Abschnitt~\ref{sec-ch13-photons});
```
Proposed:
```tex
Der Farbstoff absorbiert Licht, dessen Photonen diese Energie tragen ($h\nu=hc/\lambda=\Delta E$,
Abschnitt~\ref{sec-ch13-photons});
```
Reason: the equation trails after the relative clause as a comma apposition.

**F39** · Where: ch15_01.tex:391 · Severity: suggestion · Pattern: D
Now:
```tex
\step{Lösung} Verglichen mit dem Trimethinfarbstoff hat dieser Farbstoff
```
Proposed:
```tex
\step{Lösung} Gegenüber dem Trimethinfarbstoff hat dieser Farbstoff
```
Reason: "verglichen mit" is a calque the role file names.

**F40** · Where: ch15_01.tex:413–415 · Severity: suggestion · Pattern: A
Now:
```tex
Die
π-Elektronen enden nicht scharf am letzten Atom, und eine zusätzliche Bindungslänge an jedem Ende ist
der übliche Zuschlag dafür, aber es bleibt eine Wahl.
```
Proposed:
```tex
Die
π-Elektronen enden nicht scharf am letzten Atom; eine zusätzliche Bindungslänge an jedem Ende ist
der übliche Zuschlag dafür. Es bleibt aber eine Wahl.
```
Reason: ", und …, aber" chain; the closing caveat deserves its own sentence.

**F41** · Where: ch15_01.tex:440–441 · Severity: suggestion · Pattern: B
Now:
```tex
für die längste, nahe den Energien sichtbarer
Photonen, die von
```
Proposed:
```tex
für die längste. Diese Abstände liegen nahe den Energien sichtbarer
Photonen, die von
```
Reason: the comparison trails as a verbless tail after a list of values.

**F42** · Where: ch15_01.tex:444–446 · Severity: suggestion · Pattern: B
Now:
```tex
würde eine Kette mit
einer einzigen CH-Gruppe bei etwa \SI{\val{s151-lam-c1}}{\nano\metre} absorbieren, im Ultravioletten,
und eine viel längere Kette im Infraroten.
```
Proposed:
```tex
würde eine Kette mit
einer einzigen CH-Gruppe bei etwa \SI{\val{s151-lam-c1}}{\nano\metre} absorbieren, also im
Ultravioletten, eine viel längere Kette dagegen im Infraroten.
```
Reason: "im Ultravioletten" trails after the verb and is then followed by an elliptic second subject.

**F43** · Where: ch15_01.tex:476–478 · Severity: should-fix · Pattern: B
Now:
```tex
Mit diesem Kasten liegt die Absorption bei etwa
\SI{\val{s151-bc-lam}}{\nano\metre}, im nahen Infrarot, beim \val{s151-bc-ratio}-Fachen des in Hexan
gemessenen Maximums von \SI{\val{s151-bc-meas}}{\nano\metre}, das im Blauen liegt.
```
Proposed:
```tex
Mit diesem Kasten liegt die Absorption bei etwa
\SI{\val{s151-bc-lam}}{\nano\metre} im nahen Infrarot. Das ist das \val{s151-bc-ratio}-Fache des in
Hexan gemessenen Maximums von \SI{\val{s151-bc-meas}}{\nano\metre}, das im Blauen liegt.
```
Reason: three appositions in a row after one verb; the reader loses what "beim …-Fachen" attaches to.

### ch15_01_practice.tex

**F44** · Where: ch15_01_practice.tex:8–10 · Severity: suggestion · Pattern: B
Now:
```tex
Ein Elektron ist in einem Kasten von
\SI{\val{s151-p1-L}}{\nano\metre} Länge eingeschlossen, etwa der Länge einer kurzen konjugierten
Kette.
```
Proposed:
```tex
Ein Elektron ist in einem Kasten von
\SI{\val{s151-p1-L}}{\nano\metre} Länge eingeschlossen; das entspricht etwa der Länge einer kurzen
konjugierten Kette.
```
Reason: dative apposition after the participle, far from "Länge".

**F45** · Where: ch15_01_practice.tex:11 · Severity: should-fix · Pattern: C
Now:
```tex
Wellenlänge des Lichts, das das Elektron von $n=1$ nach $n=2$ anhebt,
```
Proposed:
```tex
Wellenlänge des Lichts, mit dem sich das Elektron von $n=1$ nach $n=2$ anheben lässt,
```
Reason: "das das": both neuter, so the light can be read as lifted by the electron.

**F46** · Where: ch15_01_practice.tex:32–33 · Severity: suggestion · Pattern: B
Now:
```tex
Vergleichen Sie sie mit dem Kasten, den das Modell dieser Kette zuordnet, \val{s151-bc-nb}
Bindungslängen von je \SI{\val{s151-d-pm}}{\pico\metre}, und sagen Sie,
```
Proposed:
```tex
Vergleichen Sie sie mit dem Kasten aus \val{s151-bc-nb} Bindungslängen von je
\SI{\val{s151-d-pm}}{\pico\metre}, den das Modell dieser Kette zuordnet, und sagen Sie,
```
Reason: the size of the box trails after its relative clause as an apposition.

**F47** · Where: ch15_01_practice.tex:42–43 · Severity: suggestion · Pattern: B
Now:
```tex
eindimensionalen Kasten von genau \SI{\val{s151-p7-Lcm}}{\centi\metre} Länge, einer zur
Veranschaulichung gewählten Größe.
```
Proposed:
```tex
eindimensionalen Kasten von genau \SI{\val{s151-p7-Lcm}}{\centi\metre} Länge (zur
Veranschaulichung gewählt).
```
Reason: trailing apposition ", einer … gewählten Größe" (as Ch10 F60).

### ch15_01_solutions.tex

**F48** · Where: ch15_01_solutions.tex:72–74 · Severity: should-fix · Pattern: C
Now:
```tex
das legt nahe, dass etwas, das
das Modell vernachlässigt, etwa der Wechsel kurzer und langer Bindungen entlang der Kette, den Abstand
vergrößert.}
```
Proposed:
```tex
das legt nahe, dass das Modell
etwas vernachlässigt, das den Abstand vergrößert, etwa den Wechsel kurzer und langer Bindungen
entlang der Kette.}
```
Reason: "das das" and a 15-word insertion between subject and verb of the "dass" clause.

**F49** · Where: ch15_01_solutions.tex:106–108 · Severity: suggestion · Pattern: D
Now:
```tex
Die
Niveaus liegen, verglichen mit der Energie selbst, so dicht, dass sie für alle praktischen Zwecke ein
Kontinuum bilden.
```
Proposed:
```tex
Gemessen
an der Energie selbst liegen die Niveaus so dicht, dass sie praktisch ein
Kontinuum bilden.
```
Reason: two calques in one sentence ("verglichen mit", "für alle praktischen Zwecke").

**F50** · Where: ch15_01_solutions.tex:132–133 · Severity: suggestion · Pattern: B
Now:
```tex
die Unschärferelation ist also erfüllt, mit wenig
Spielraum.
```
Proposed:
```tex
die Unschärferelation ist also mit wenig
Spielraum erfüllt.
```
Reason: the qualifier trails after the participle.

### ch15_02.tex

**F51** · Where: ch15_02.tex:35 · Severity: suggestion · Pattern: D
Now:
```tex
wobei die partiellen Ableitungen die aus Abschnitt~\ref{sec-ch02-dependence} sind.
```
Proposed:
```tex
mit den partiellen Ableitungen aus Abschnitt~\ref{sec-ch02-dependence}.
```
Reason: "die partiellen Ableitungen die aus … sind" renders "are those of Section …".

**F52** · Where: ch15_02.tex:38 · Severity: suggestion · Pattern: B
Now:
```tex
versuchen wir es mit einem Produkt aus einer Funktion von $x$ allein und einer Funktion von $y$ allein, $\psi(x,y)=\psi_{n_x}(x)\,\psi_{n_y}(y)$; die Bezeichnungen
```
Proposed:
```tex
versuchen wir es mit einem Produkt $\psi(x,y)=\psi_{n_x}(x)\,\psi_{n_y}(y)$ aus einer Funktion von $x$ allein und einer Funktion von $y$ allein; die Bezeichnungen
```
Reason: the formula names "einem Produkt" and belongs right after it (§3c).

**F53** · Where: ch15_02.tex:50–51 · Severity: suggestion · Pattern: A
Now:
```tex
Ihre Summe ist überall gleich der Konstante $E$, und eine Bewegung entlang $x$
bei festem $y$ lässt den zweiten Term unverändert;
```
Proposed:
```tex
Ihre Summe ist überall gleich der Konstante $E$. Eine Bewegung entlang $x$
bei festem $y$ lässt den zweiten Term unverändert;
```
Reason: a premise and the argument built on it run into one ", und … ; also …, und" chain.

**F54** · Where: ch15_02.tex:62–64 · Severity: suggestion · Pattern: A
Now:
```tex
also ist
$E_x=n_x^2h^2/(8mL_x^2)$, und ebenso gilt für die Bewegung entlang $y$ die Beziehung
$E_y=n_y^2h^2/(8mL_y^2)$.
```
Proposed:
```tex
also ist
$E_x=n_x^2h^2/(8mL_x^2)$. Ebenso gilt für die Bewegung entlang $y$ die Beziehung
$E_y=n_y^2h^2/(8mL_y^2)$.
```
Reason: ", also …, und ebenso" chain.

**F55** · Where: ch15_02.tex:71 · Severity: suggestion · Pattern: D
Now:
```tex
Der tiefste Zustand, $(n_x,n_y)=(1,1)$, trägt Nullpunktsenergie aus beiden Richtungen.
```
Proposed:
```tex
Der tiefste Zustand $(n_x,n_y)=(1,1)$ hat Nullpunktsenergie aus beiden Richtungen.
```
Reason: "trägt Nullpunktsenergie" renders "carries"; the formula needs no commas at its noun.

**F56** · Where: ch15_02.tex:79–81 · Severity: should-fix · Pattern: D
Now:
```tex
Ihr Vorfaktor zerfällt in
$(4/(L_xL_y))^{1/2}=(2/L_x)^{1/2}(2/L_y)^{1/2}$, einen Faktor für jeden Sinus, und das Integral von
$|\psi|^2$ über das Rechteck wird zuerst über $x$ bei festem $y$ und dann über $y$ genommen.
```
Proposed:
```tex
Ihr Vorfaktor zerfällt in einen Faktor für jeden Sinus:
$(4/(L_xL_y))^{1/2}=(2/L_x)^{1/2}(2/L_y)^{1/2}$. Das Integral von
$|\psi|^2$ über das Rechteck berechnen wir zuerst über $x$ bei festem $y$ und dann über $y$.
```
Reason: "zerfällt in [Gleichung], einen Faktor" makes the equation the object; "das Integral wird genommen" renders "is taken".

**F57** · Where: ch15_02.tex:118–119 · Severity: suggestion · Pattern: B
Now:
```tex
In
einem Quadrat, $L_x=L_y=L$, hängt
```
Proposed:
```tex
In
einem Quadrat ($L_x=L_y=L$) hängt
```
Reason: comma apposition of a condition; parentheses as in §3c.

**F58** · Where: ch15_02.tex:137–139 · Severity: suggestion · Pattern: B
Now:
```tex
und das Paar spaltet sich in $\val{s152-e12}$ und
$\val{s152-e21}$ Einheiten von $h^2/(8mL_x^2)$ auf, mit einem Abstand von \val{s152-split}
Einheiten.
```
Proposed:
```tex
und das Paar spaltet sich in $\val{s152-e12}$ und
$\val{s152-e21}$ Einheiten von $h^2/(8mL_x^2)$ auf. Die beiden Niveaus liegen \val{s152-split}
Einheiten auseinander.
```
Reason: the "mit"-tail after the verb particle "auf".

**F59** · Where: ch15_02.tex:146–147 · Severity: suggestion · Pattern: B
Now:
```tex
dessen Seite entlang $y$ um \val{s152-stretch-pct}\,\%
  länger ist, $L_y=\val{s152-stretch}L_x$, nach
```
Proposed:
```tex
dessen Seite entlang $y$ um \val{s152-stretch-pct}\,\%
  länger ist ($L_y=\val{s152-stretch}L_x$), nach
```
Reason: the formula trails after the relative clause and before "nach Gl."

**F60** · Where: ch15_02.tex:173–174 · Severity: suggestion · Pattern: D
Now:
```tex
Es zählt dabei eine Symmetrie, die
gleichwertige Richtungen vertauscht,
```
Proposed:
```tex
Entscheidend ist dabei eine Symmetrie, die
gleichwertige Richtungen vertauscht,
```
Reason: "Es zählt eine Symmetrie" renders "The symmetry that counts".

**F61** · Where: ch15_02.tex:179–181 · Severity: suggestion · Pattern: C
Now:
```tex
ist jede Summe zweier Lösungen
mit derselben Energie $E$, jede mit einer Konstante multipliziert, wieder eine Lösung mit dieser
Energie.
```
Proposed:
```tex
ist jede Summe zweier Lösungen
mit derselben Energie $E$ wieder eine Lösung mit dieser Energie, wobei jede Lösung vorher mit einer
Konstante multipliziert sein darf.
```
Reason: the absolute participle "jede mit einer Konstante multipliziert" splits subject and predicate.

**F62** · Where: ch15_02.tex:190–191 · Severity: should-fix · Pattern: B
Now:
```tex
Ein Halbleiter absorbiert Licht, wenn ein Photon ein Elektron über seine Bandlücke hebt, die
Energiedifferenz zwischen den besetzten und den leeren Zuständen.
```
Proposed:
```tex
Ein Halbleiter absorbiert Licht, wenn ein Photon ein Elektron über die Bandlücke des Halbleiters
hebt, also über die Energiedifferenz zwischen den besetzten und den leeren Zuständen.
```
Reason: "seine" can point to photon, electron or semiconductor, and the definition trails after the verb.

**F63** · Where: ch15_02.tex:201–203 · Severity: suggestion · Pattern: B
Now:
```tex
Sie verschob sich zum Blauen hin,
proportional zum Kehrwert des Quadrats ihres mittleren Radius; das ist das $1/L^2$ des Kastens, in
einer Messung sichtbar.
```
Proposed:
```tex
Sie verschob sich proportional zum
Kehrwert des Quadrats des mittleren Kristallradius zum Blauen hin; in dieser Messung wird das $1/L^2$
des Kastens sichtbar.
```
Reason: "ihres" can point to the absorption or the crystals; "in einer Messung sichtbar" is a verbless tail.

**F64** · Where: ch15_02.tex:228–230 · Severity: should-fix · Pattern: C
Now:
```tex
Kolloidale CdSe-Teilchen mit Größen von etwa \val{s152-qd-slo} bis \SI{\val{s152-qd-shi}}{\nano\metre}
wurden durch eine Synthese zugänglich, die die Gruppe von Moungi Bawendi \val{s152-qd-murray-year}
einführte.
```
Proposed:
```tex
Die Gruppe von Moungi Bawendi führte \val{s152-qd-murray-year} eine Synthese ein, durch die
kolloidale CdSe-Teilchen mit Größen von etwa \val{s152-qd-slo} bis \SI{\val{s152-qd-shi}}{\nano\metre}
zugänglich wurden.
```
Reason: "die die Gruppe … einführte": OS's "die die" pattern; the first "die" can be read as subject.

**F65** · Where: ch15_02.tex:235–236 · Severity: should-fix · Pattern: C
Now:
```tex
Die Fehlstelle, die es zurücklässt, ein positiv geladenes Loch, ist
ebenfalls eingeschlossen und trägt eine eigene Kastenenergie bei,
```
Proposed:
```tex
Das Elektron hinterlässt eine Fehlstelle (ein positiv geladenes Loch). Auch dieses
Loch ist eingeschlossen und trägt eine eigene Kastenenergie bei,
```
Reason: relative clause plus apposition before the verb; in "die es zurücklässt" both "die" and "es" can be subject.

**F66** · Where: ch15_02.tex:245 · Severity: should-fix · Pattern: B
Now:
```tex
Nehmen wir an, dass die kleinsten CdSe-Quantenpunkte, \SI{\val{s152-qd-slo}}{\nano\metre}, bei etwa
```
Proposed:
```tex
Nehmen wir an, dass die kleinsten CdSe-Quantenpunkte von \SI{\val{s152-qd-slo}}{\nano\metre} Größe bei etwa
```
Reason: a bare length in commas after "Quantenpunkte" reads as a list item; the next sentence already says "von … Größe".

**F67** · Where: ch15_02.tex:256–257 · Severity: suggestion · Pattern: A
Now:
```tex
Die Wände aus Abschnitt~\ref{sec-ch15-box} waren unendlich hoch, reale Wände sind es nicht, und eine
Wand endlicher Höhe ändert das Bild qualitativ.
```
Proposed:
```tex
Die Wände aus Abschnitt~\ref{sec-ch15-box} waren unendlich hoch; reale Wände sind es nicht. Eine
Wand endlicher Höhe ändert das Bild qualitativ.
```
Reason: three main clauses chained with comma and ", und".

**F68** · Where: ch15_02.tex:266 · Severity: suggestion · Pattern: G
Now:
```tex
und Bringen der Terme mit $\psi$ auf die rechte Seite ergibt
```
Proposed:
```tex
und bringen wir die Terme mit $\psi$ auf die rechte Seite, so ergibt sich
```
Reason: "Bringen der Terme … ergibt" is a nominalized "bringing"; unlike "Logarithmieren" (§3a) it is not an established name of an operation.

**F69** · Where: ch15_02.tex:282 · Severity: suggestion · Pattern: B
Now:
```tex
wobei $\kappa$ die Abklingkonstante ist, mit der Einheit einer reziproken Länge.
```
Proposed:
```tex
wobei $\kappa$ die Abklingkonstante ist; sie hat die Einheit einer reziproken Länge.
```
Reason: "mit"-tail after the verb.

**F70** · Where: ch15_02.tex:285–286 · Severity: suggestion · Pattern: E
Now:
```tex
Die Funktion $\mathrm{e}^{-\kappa x}$ fällt jedes Mal um den Faktor e, auf etwa
\val{s152-e1-pct}\,\% ihres Werts, wenn $x$ um $1/\kappa$ wächst.
```
Proposed:
```tex
Jedes Mal, wenn $x$ um $1/\kappa$ wächst, fällt die Funktion $\mathrm{e}^{-\kappa x}$ um den Faktor e
auf etwa \val{s152-e1-pct}\,\% ihres Werts.
```
Reason: the condition comes last, after an apposition; German puts the known step first and the result last.

**F71** · Where: ch15_02.tex:287–288 · Severity: should-fix · Pattern: B
Now:
```tex
Ihr Logarithmus, $-\kappa x$, liegt auf einer
Geraden, dem halblogarithmischen Diagramm aus Abschnitt~\ref{sec-ch00-calculus}.
```
Proposed:
```tex
Ihr Logarithmus $-\kappa x$ liegt im halblogarithmischen
Diagramm aus Abschnitt~\ref{sec-ch00-calculus} auf einer Geraden.
```
Reason: the dative apposition makes the straight line itself "the semi-log plot".

**F72** · Where: ch15_02.tex:294–296 · Severity: should-fix · Pattern: A
Now:
```tex
Die wachsende Exponentialfunktion $\mathrm{e}^{+\kappa x}$ löst dieselbe Gleichung, aber in einer Wand
ohne Ende würde sie über alle Grenzen wachsen, was eine zulässige Wellenfunktion nicht darf, und es
bleibt nur die abklingende Lösung.
```
Proposed:
```tex
Die wachsende Exponentialfunktion $\mathrm{e}^{+\kappa x}$ löst dieselbe Gleichung. In einer Wand
ohne Ende würde sie aber über alle Grenzen wachsen, was eine zulässige Wellenfunktion nicht darf;
es bleibt nur die abklingende Lösung.
```
Reason: ", aber …, was …, und es bleibt" runs four clauses into one sentence.

**F73** · Where: ch15_02.tex:299–300 · Severity: suggestion · Pattern: B
Now:
```tex
In einer Wand endlicher Breite treten beide Exponentialfunktionen auf, mit Anteilen, die durch das
Anschließen der Wellen an beiden Rändern der Wand festgelegt sind.
```
Proposed:
```tex
In einer Wand endlicher Breite treten beide Exponentialfunktionen auf; ihre Anteile sind durch das
Anschließen der Wellen an beiden Rändern der Wand festgelegt.
```
Reason: "mit Anteilen, die" trails after the verb particle "auf".

**F74** · Where: ch15_02.tex:308–309 · Severity: suggestion · Pattern: B
Now:
```tex
Jedes Potential, das über $E$
ansteigt, steil oder sanft, hat
```
Proposed:
```tex
Jedes Potential, das steil oder sanft über $E$
ansteigt, hat
```
Reason: "steil oder sanft" trails after the verb of the relative clause.

**F75** · Where: ch15_02.tex:321–322 · Severity: suggestion · Pattern: B
Now:
```tex
die Wellenfunktion fällt also innerhalb von $1/\kappa=\SI{\val{s152-pen1}}{\nano\metre}$, etwa der
Größe eines Atoms, um den Faktor e.
```
Proposed:
```tex
die Wellenfunktion fällt also innerhalb von $1/\kappa=\SI{\val{s152-pen1}}{\nano\metre}$ (etwa der
Größe eines Atoms) um den Faktor e.
```
Reason: the comparison in commas splits "innerhalb von … um den Faktor e".

**F76** · Where: ch15_02.tex:330–332 · Severity: should-fix · Pattern: C
Now:
```tex
Dort verbindet dieselbe Stetigkeit von $\psi$ und seiner Steigung,
auf beide Exponentialfunktionen angewandt, sie mit einer neuen Welle, die jenseits der Wand
weiterläuft.
```
Proposed:
```tex
Wenden wir dort dieselbe Stetigkeit von $\psi$ und seiner Steigung
auf beide Exponentialfunktionen an, so schließt die Wellenfunktion an eine neue Welle an, die
jenseits der Wand weiterläuft.
```
Reason: a participle insertion between verb and object, and "sie" can point to the wavefunction, the slope or the exponentials.

**F77** · Where: ch15_02.tex:370–372 · Severity: suggestion · Pattern: B
Now:
```tex
Eine Verdopplung der Breite auf
\SI{\val{s152-tr-b-d}}{\nano\metre} verdoppelt den Exponenten auf \val{s152-tr-b-x} und quadriert den
Anteil, auf $\val{s152-tr-b-m}\times10^{\val{s152-tr-b-e}}$.
```
Proposed:
```tex
Eine Verdopplung der Breite auf
\SI{\val{s152-tr-b-d}}{\nano\metre} verdoppelt den Exponenten auf \val{s152-tr-b-x} und quadriert den
Anteil; dieser beträgt dann $\val{s152-tr-b-m}\times10^{\val{s152-tr-b-e}}$.
```
Reason: ", auf [Wert]" is a dangling tail after the verb.

**F78** · Where: ch15_02.tex:376–378 · Severity: suggestion · Pattern: B
Now:
```tex
Er hängt von der Masse des
Teilchens und von der Höhe der Barriere über seiner Energie ab, beides über die Quadratwurzel in
$\kappa$.
```
Proposed:
```tex
Er hängt über die Quadratwurzel in $\kappa$ von der Masse des
Teilchens und von der Höhe der Barriere über seiner Energie ab.
```
Reason: "beides über …" trails after the verb particle.

**F79** · Where: ch15_02.tex:378 · Severity: suggestion · Pattern: D
Now:
```tex
Und der Anteil ist nie exakt null,
```
Proposed:
```tex
Schließlich ist der Anteil nie exakt null,
```
Reason: the sentence-initial "Und" of the third item renders the English "And"; German marks the last of three predictions.

**F80** · Where: ch15_02.tex:385–386 · Severity: suggestion · Pattern: B
Now:
```tex
Die Energie eines freien Teilchens ist durch seine Wellenlänge festgelegt, $\lambda=h/p$ mit
$E=p^2/(2m)$, und
```
Proposed:
```tex
Die Energie eines freien Teilchens ist durch seine Wellenlänge festgelegt ($\lambda=h/p$ mit
$E=p^2/(2m)$), und
```
Reason: formulas trail after the participle as a comma apposition.

**F81** · Where: ch15_02.tex:396–397 · Severity: suggestion · Pattern: B
Now:
```tex
über einer
leitenden Oberfläche gehalten, im Abstand von etwa zwei Atomdurchmessern.
```
Proposed:
```tex
über einer
leitenden Oberfläche gehalten, das sind etwa zwei Atomdurchmesser.
```
Reason: "im Abstand von" after the verb repeats the distance already given as a tail.

**F82** · Where: ch15_02.tex:398–401 · Severity: should-fix · Pattern: B
Now:
```tex
Die Barriere ist durch die Austrittsarbeit aus
Abschnitt~\ref{sec-ch13-photons} festgelegt, die kleinste Energie, die nötig ist, um ein Elektron aus
dem Metall zu lösen; die gemessene Barrierenhöhe ist also bereits $V_0-E$, die Höhe der Barriere über
der eigenen Energie des Elektrons.
```
Proposed:
```tex
Die Barriere ist durch die Austrittsarbeit aus
Abschnitt~\ref{sec-ch13-photons} festgelegt, also durch die kleinste Energie, die nötig ist, um ein
Elektron aus dem Metall zu lösen. Die gemessene Barrierenhöhe ist daher bereits die Höhe $V_0-E$ der
Barriere über der eigenen Energie des Elektrons.
```
Reason: two trailing nominative appositions after the verb in one sentence.

**F83** · Where: ch15_02.tex:418–419 · Severity: suggestion · Pattern: E
Now:
```tex
Gesucht ist der Faktor, um den sich der Tunnelstrom ändert, für die erwartete
Barrierenhöhe von \SI{\val{s152-phi5}}{\electronvolt} und für die untere Schranke von
```
Proposed:
```tex
Gesucht ist der Faktor, um den sich der Tunnelstrom ändert, einmal für die erwartete
Barrierenhöhe von \SI{\val{s152-phi5}}{\electronvolt} und einmal für die untere Schranke von
```
Reason: the "für"-phrases after the relative clause first seem to belong to "ändert"; "einmal … einmal" marks the two cases.

**F84** · Where: ch15_02.tex:422 · Severity: suggestion · Pattern: A
Now:
```tex
\step{Vorgehen} Der Strom ist proportional zum durchgelassenen Anteil, nach
```
Proposed:
```tex
\step{Vorgehen} Der Strom ist proportional zum durchgelassenen Anteil; nach
```
Reason: two main clauses joined by a bare comma.

**F85** · Where: ch15_02.tex:487–489 · Severity: should-fix · Pattern: C
Now:
```tex
Der Ersatz von Wasserstoff durch
Deuterium verlangsamt daher eine Reaktion, die tunnelt, weit stärker als eine, die über ihre Barriere
hinweg verläuft und in die die Masse nur schwach eingeht.
```
Proposed:
```tex
Der Ersatz von Wasserstoff durch
Deuterium verlangsamt daher eine Reaktion, die tunnelt, weit stärker als eine, die über ihre Barriere
hinweg verläuft; in eine solche Reaktion geht die Masse nur schwach ein.
```
Reason: "in die die Masse": OS's "die die" pattern at the end of a two-relative-clause comparison.

**F86** · Where: ch15_02.tex:493–494 · Severity: suggestion · Pattern: A
Now:
```tex
Ein Wasserstoffatom ist ein Proton und ein Elektron, die sich gemeinsam bewegen, und
die Reaktion wird als Tunneln von Wasserstoff beschrieben.
```
Proposed:
```tex
Ein Wasserstoffatom besteht aus einem Proton und einem Elektron, die sich gemeinsam bewegen;
die Reaktion wird als Tunneln von Wasserstoff beschrieben.
```
Reason: "ist ein Proton und ein Elektron" renders "is a proton and an electron"; ", und" chain.

**F87** · Where: ch15_02.tex:495–497 · Severity: suggestion · Pattern: B
Now:
```tex
durchläuft das Enzym seinen Katalysezyklus \val{s152-slo-kcat}-mal
pro Sekunde, $k_\mathrm{cat}=\SI{\val{s152-slo-kcat}}{\per\second}$
(Abschnitt~\ref{sec-ch11-catalysis}).
```
Proposed:
```tex
durchläuft das Enzym seinen Katalysezyklus \val{s152-slo-kcat}-mal
pro Sekunde ($k_\mathrm{cat}=\SI{\val{s152-slo-kcat}}{\per\second}$,
Abschnitt~\ref{sec-ch11-catalysis}).
```
Reason: the formula trails after the sentence as a comma apposition.

**F88** · Where: ch15_02.tex:505–506 · Severity: suggestion · Pattern: B
Now:
```tex
Dieses Verhältnis der Geschwindigkeitskonstanten für das leichte und das schwere
Isotop, hier $k_\mathrm{cat,H}/k_\mathrm{cat,D}$, ist der
```
Proposed:
```tex
Dieses Verhältnis der Geschwindigkeitskonstanten für das leichte und das schwere
Isotop (hier $k_\mathrm{cat,H}/k_\mathrm{cat,D}$) ist der
```
Reason: comma-bracketed formula between subject and verb.

**F89** · Where: ch15_02.tex:509–510 · Severity: suggestion · Pattern: B
Now:
```tex
steigt eine Reaktion über
ihre Barriere, den Pass in Abbildung~\ref{fig-ch11-cls-surface}, und
```
Proposed:
```tex
steigt eine Reaktion über
ihre Barriere (den Pass in Abbildung~\ref{fig-ch11-cls-surface}), und
```
Reason: accusative apposition followed by ", und" reads as a second object.

**F90** · Where: ch15_02.tex:542–543 · Severity: should-fix · Pattern: B
Now:
```tex
\val{s152-cr-n} Eisenatome einzeln zu einem Ring auf einer Kupferoberfläche zusammen, dem ersten
\term{Quantum Corral} (engl. \engl{\textit{corral}}, Pferch).
```
Proposed:
```tex
\val{s152-cr-n} Eisenatome einzeln zu einem Ring auf einer Kupferoberfläche zusammen. Das war der erste
\term{Quantum Corral} (engl. \engl{\textit{corral}}, Pferch).
```
Reason: the defining term trails as a dative apposition after the verb particle "zusammen".

### ch15_02_practice.tex

**F91** · Where: ch15_02_practice.tex:5–7 · Severity: should-fix · Pattern: C
Now:
```tex
Geben Sie die Kombinationen $(n_x,n_y,n_z)$ an, die die
fünf tiefsten Energieniveaus ergeben, die Energie jedes Niveaus in Einheiten von $h^2/(8mL^2)$ und
die Zahl der Zustände, die sich jedes Niveau teilen.}
```
Proposed:
```tex
Geben Sie an, welche Kombinationen $(n_x,n_y,n_z)$ die
fünf tiefsten Energieniveaus ergeben, welche Energie jedes Niveau in Einheiten von $h^2/(8mL^2)$ hat
und wie viele Zustände sich jedes Niveau teilen.}
```
Reason: "die die" (both plural, subject or object), and the two further objects stand after the particle "an".

**F92** · Where: ch15_02_practice.tex:9 · Severity: suggestion · Pattern: B
Now:
```tex
doppelt so lang ist wie die Seite entlang $x$, $L_y=2L_x$.
```
Proposed:
```tex
doppelt so lang ist wie die Seite entlang $x$ ($L_y=2L_x$).
```
Reason: trailing formula apposition.

**F93** · Where: ch15_02_practice.tex:38–39 · Severity: suggestion · Pattern: B
Now:
```tex
Aktivierungsenergie $\val{s152-p6-ea2}\ \mathrm{kJ\,mol^{-1}}$ beträgt, ein für diesen Vergleich
gewählter Wert.}
```
Proposed:
```tex
Aktivierungsenergie $\val{s152-p6-ea2}\ \mathrm{kJ\,mol^{-1}}$ beträgt (ein für diesen Vergleich
gewählter Wert).}
```
Reason: the role file's example: ", ein … Wert" as a trailing nominative apposition.

**F94** · Where: ch15_02_practice.tex:48 · Severity: suggestion · Pattern: B
Now:
```tex
proportional zum durchgelassenen Anteil, Gl.~\ref{eq-ch15-tun-trans}.
```
Proposed:
```tex
proportional zum durchgelassenen Anteil (Gl.~\ref{eq-ch15-tun-trans}).
```
Reason: a bare equation reference as an apposition.

**F95** · Where: ch15_02_practice.tex:52–53 · Severity: suggestion · Pattern: E
Now:
```tex
gemessenen Isotopeneffekt von \val{s152-slo-kie} ist, und den
durchgelassenen Anteil für Wasserstoff.
```
Proposed:
```tex
gemessenen Isotopeneffekt von \val{s152-slo-kie} ist. Bestimmen Sie außerdem den
durchgelassenen Anteil für Wasserstoff.
```
Reason: the second object of "Bestimmen Sie" comes after a 25-word relative clause.

### ch15_02_solutions.tex

**F96** · Where: ch15_02_solutions.tex:18–20 · Severity: suggestion · Pattern: F
Now:
```tex
Die Gleichheit ist ein arithmetischer
Zufall des Seitenverhältnisses, eine zufällige Entartung, und jede kleine Änderung des Verhältnisses
hebt sie auf.
```
Proposed:
```tex
Die Gleichheit folgt allein aus der
Arithmetik des Seitenverhältnisses; sie ist eine zufällige Entartung, und jede kleine Änderung des
Verhältnisses hebt sie auf.
```
Reason: "Zufall …, eine zufällige" repeats the stem in an apposition.

**F97** · Where: ch15_02_solutions.tex:111–113 · Severity: suggestion · Pattern: B
Now:
```tex
Der Wasserstoff schwingt außerdem in seiner
C-H-Bindung, bevor er übertragen wird, mit einer Nullpunktsenergie, die für Deuterium eine andere ist,
und das Protein
```
Proposed:
```tex
Der Wasserstoff schwingt außerdem in seiner
C-H-Bindung mit einer Nullpunktsenergie, die für Deuterium eine andere ist, bevor er übertragen wird,
und das Protein
```
Reason: the "mit"-phrase is separated from "schwingt" by the "bevor" clause.

**F98** · Where: ch15_02_solutions.tex:122–123 · Severity: should-fix · Pattern: C
Now:
```tex
Das Niveau spaltet sich in drei Niveaus auf, die
sich jeweils zwei Zustände teilen.
```
Proposed:
```tex
Das Niveau spaltet sich in drei Niveaus mit
jeweils zwei Zuständen auf.
```
Reason: in "die sich jeweils zwei Zustände teilen" the "die" can be subject or object (both plural).

**F99** · Where: ch15_02_solutions.tex:123–125 · Severity: should-fix · Pattern: C
Now:
```tex
Der gestreckte Kasten sieht nach einer Vierteldrehung um die
$z$-Achse, die $x$ und $y$ vertauscht, immer noch gleich aus, sodass Zustände, die sich nur durch
Vertauschen von $n_x$ und $n_y$ unterscheiden, entartet bleiben.
```
Proposed:
```tex
Eine Vierteldrehung um die $z$-Achse vertauscht $x$ und $y$, und danach sieht der gestreckte
Kasten immer noch gleich aus. Zustände, die sich nur durch Vertauschen von $n_x$ und $n_y$
unterscheiden, bleiben daher entartet.
```
Reason: "die $x$ und $y$ vertauscht" can point to the quarter turn or the axis, inside a "sieht … aus" bracket.

### ch15_03.tex

**F100** · Where: ch15_03.tex:6–7 · Severity: suggestion · Pattern: D
Now:
```tex
deren Energien $(v+\frac{1}{2})h\nu$
in gleichen Stufen ansteigen, beginnend eine halbe Stufe über dem Boden der Potentialmulde;
```
Proposed:
```tex
deren Energien $(v+\frac{1}{2})h\nu$
in gleichen Stufen ansteigen und eine halbe Stufe über dem Boden der Potentialmulde beginnen;
```
Reason: the trailing present participle "beginnend" renders the English "-ing" clause.

**F101** · Where: ch15_03.tex:12–13 · Severity: suggestion · Pattern: B
Now:
```tex
ist um den Faktor \val{s153-hd-wnratio3} kleiner als die von
$\mathrm{H_2}$, nahe an $2^{1/2}$.
```
Proposed:
```tex
ist um den Faktor \val{s153-hd-wnratio3} (nahe an $2^{1/2}$) kleiner als die
von $\mathrm{H_2}$.
```
Reason: "nahe an $2^{1/2}$" trails after "H₂" and seems to describe it.

**F102** · Where: ch15_03.tex:26–28 · Severity: should-fix · Pattern: A
Now:
```tex
Zurück bei realen Molekülen verrät die Leiter die Steifigkeit jeder Bindung,
eine Energie, die kein Abkühlen entfernt, und eine Streuung der Bindungslängen, die nie verschwindet,
und sie löst das Rätsel der beiden Wasserstoffmoleküle.
```
Proposed:
```tex
Zurück bei realen Molekülen verrät die Leiter dreierlei: die Steifigkeit jeder Bindung,
eine Energie, die sich durch Abkühlen nicht entfernen lässt, und eine Streuung der Bindungslängen, die
nie verschwindet. Schließlich löst die Leiter das Rätsel der beiden Wasserstoffmoleküle.
```
Reason: "eine Energie" first reads as an apposition to "Steifigkeit", "die kein Abkühlen entfernt" can be read with "die" as subject, and ", und sie löst" adds a fourth clause.

**F103** · Where: ch15_03.tex:38–39 · Severity: suggestion · Pattern: B
Now:
```tex
die
Steifigkeit der Feder misst, in Newton pro Meter ($\mathrm{N\,m^{-1}}$).
```
Proposed:
```tex
die
Steifigkeit der Feder in Newton pro Meter ($\mathrm{N\,m^{-1}}$) misst.
```
Reason: the unit trails after the verb of the subordinate clause.

**F104** · Where: ch15_03.tex:49–50 · Severity: suggestion · Pattern: D
Now:
```tex
Die Kraft ist das Negative der Steigung dieser Kurve,
$F=-\mathrm{d}V/\mathrm{d}x$, sodass
```
Proposed:
```tex
Die Kraft ist die negative Steigung dieser Kurve
($F=-\mathrm{d}V/\mathrm{d}x$), sodass
```
Reason: "das Negative der Steigung" renders "the negative of the slope"; trailing formula.

**F105** · Where: ch15_03.tex:83–84 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\frac{1}{2}k_\mathrm{f}x_\mathrm{U}^2$, in jedem Augenblick derselbe Wert, weil
$\sin^2+\cos^2=1$ ist.
```
Proposed:
```tex
${}=\frac{1}{2}k_\mathrm{f}x_\mathrm{U}^2$. Wegen $\sin^2+\cos^2=1$ hat die Energie in jedem
Augenblick diesen Wert.
```
Reason: the main point ("in jedem Augenblick derselbe Wert") is a verbless apposition after a formula.

**F106** · Where: ch15_03.tex:111–114 · Severity: should-fix · Pattern: E
Now:
```tex
Im tiefsten Niveau liegt der klassische Umkehrpunkt bei HCl
\val{s153-ex-frac}\,\% der Bindungslänge vom Minimum entfernt, bei $\mathrm{H_2}$ sind es
\val{s153-hd-frac-h2}\,\%, und doch gibt die Parabel selbst für HCl die Nullpunktsenergie bis auf
\val{s153-ex-anh}\,\% genau wieder (Beispiel~\ref{ex-ch15-osc-hcl}).
```
Proposed:
```tex
Bei HCl liegt der klassische Umkehrpunkt des tiefsten Niveaus
\val{s153-ex-frac}\,\% der Bindungslänge vom Minimum entfernt, bei $\mathrm{H_2}$ sind es
\val{s153-hd-frac-h2}\,\%. Dennoch gibt die Parabel selbst für HCl die Nullpunktsenergie bis auf
\val{s153-ex-anh}\,\% genau wieder (Beispiel~\ref{ex-ch15-osc-hcl}).
```
Reason: "bei HCl" stands directly before the value (stil_de §3a: no formula next to a number), and ", und doch" closes a 45-word chain.

**F107** · Where: ch15_03.tex:142–143 · Severity: should-fix · Pattern: C
Now:
```tex
Diese Kombination ist die \term{reduzierte Masse} des Paares, die Größe, die in
Gl.~\ref{eq-ch11-cls-vrel} die Relativgeschwindigkeit zweier stoßender Moleküle festgelegt hat.
```
Proposed:
```tex
Diese Kombination ist die \term{reduzierte Masse} des Paares. Dieselbe Größe hat in
Gl.~\ref{eq-ch11-cls-vrel} die Relativgeschwindigkeit zweier stoßender Moleküle festgelegt.
```
Reason: trailing apposition ", die Größe, die"; in "die in Gl. … die Relativgeschwindigkeit" either "die" can be the subject.

**F108** · Where: ch15_03.tex:144–145 · Severity: suggestion · Pattern: F
Now:
```tex
Mit dieser Masse
schwingt ein zweiatomiges Molekül mit der Kreisfrequenz
```
Proposed:
```tex
Für ein zweiatomiges
Molekül ergibt sich damit die Kreisfrequenz
```
Reason: "mit der … schwingt. Mit dieser Masse schwingt … mit der": "mit" three times and "schwingt" twice in two lines.

**F109** · Where: ch15_03.tex:152–154 · Severity: suggestion · Pattern: B
Now:
```tex
Wir geben die Massen von Atomen in der
atomaren Masseneinheit u an, einem Zwölftel der Masse eines Kohlenstoff-12-Atoms,
$m_\mathrm{u}=\val{s153-ex-mu-mu}\times10^{-27}\ \mathrm{kg}$.
```
Proposed:
```tex
Wir geben die Massen von Atomen in der
atomaren Masseneinheit u an. Sie ist ein Zwölftel der Masse eines Kohlenstoff-12-Atoms:
$m_\mathrm{u}=\val{s153-ex-mu-mu}\times10^{-27}\ \mathrm{kg}$.
```
Reason: two appositions after the verb particle "an".

**F110** · Where: ch15_03.tex:194–195 · Severity: suggestion · Pattern: B
Now:
```tex
fügt eine Eigenschaft hinzu, ein tiefstes Niveau eine
halbe Stufe über dem Boden der Mulde.
```
Proposed:
```tex
fügt eine Eigenschaft hinzu: ein tiefstes Niveau eine
halbe Stufe über dem Boden der Mulde.
```
Reason: trailing apposition after the particle; a colon announces it.

**F111** · Where: ch15_03.tex:199–203 · Severity: should-fix · Pattern: A
Now:
```tex
Das tiefste Niveau, $E_0=\frac{1}{2}h\nu$, ist die Nullpunktsenergie des
Oszillators\index{Nullpunktsenergie!harmonischer Oszillator}, und aus dem Grund, den
Abschnitt~\ref{sec-ch15-box} für den Kasten angegeben hat, kann ein von der Mulde festgehaltenes
Teilchen nicht in Ruhe sein; hier beträgt die kleinste Energie, die es behalten kann, genau
$\frac{1}{2}h\nu$.
```
Proposed:
```tex
Das tiefste Niveau $E_0=\frac{1}{2}h\nu$ ist die Nullpunktsenergie des
Oszillators\index{Nullpunktsenergie!harmonischer Oszillator}. Aus dem Grund, den
Abschnitt~\ref{sec-ch15-box} für den Kasten angegeben hat, kann ein von der Mulde festgehaltenes
Teilchen nicht in Ruhe sein; hier beträgt die kleinste Energie, die ihm bleibt, genau
$\frac{1}{2}h\nu$.
```
Reason: a 50-word sentence joined by ", und aus dem Grund"; in "die es behalten kann" both "die" and "es" can be subject.

**F112** · Where: ch15_03.tex:225–226 · Severity: suggestion · Pattern: B
Now:
```tex
Erneutes Ableiten nach der Produktregel, mit der Ableitung $-2a$ des Faktors $-2ax$ und der Ableitung
$-2ax\,\mathrm{e}^{-ax^2}$ der Exponentialfunktion, ergibt
```
Proposed:
```tex
Erneutes Ableiten nach der Produktregel ergibt mit der Ableitung $-2a$ des Faktors $-2ax$ und der
Ableitung $-2ax\,\mathrm{e}^{-ax^2}$ der Exponentialfunktion
```
Reason: a 20-word insertion with two formulas separates subject and verb.

**F113** · Where: ch15_03.tex:264–265 · Severity: should-fix · Pattern: C
Now:
```tex
Die Wellenfunktionen schreibt man am besten mit der skalierten Auslenkung $y=x(\mu\omega/\hbar)^{1/2}$,
die die Auslenkung in Einheiten des Umkehrpunkts des Grundzustands misst.
```
Proposed:
```tex
Die Wellenfunktionen schreibt man am besten mit der skalierten Auslenkung $y=x(\mu\omega/\hbar)^{1/2}$.
Sie misst die Auslenkung in Einheiten des Umkehrpunkts des Grundzustands.
```
Reason: "die die" (OS, P3); the first "die" can be read as object.

**F114** · Where: ch15_03.tex:297–298 · Severity: should-fix · Pattern: C
Now:
```tex
Bis auf konstante Faktoren sind die Polynome die \term{Hermite-Polynome}, die die Lösung der
Schrödinger-Gleichung eines nach dem anderen liefert.
```
Proposed:
```tex
Bis auf konstante Faktoren sind die Polynome die \term{Hermite-Polynome}; die Lösung der
Schrödinger-Gleichung liefert sie eines nach dem anderen.
```
Reason: "die die": the first "die" reads as subject until the singular "liefert" at the end.

**F115** · Where: ch15_03.tex:305 · Severity: should-fix · Pattern: C
Now:
```tex
Der Grundzustand ganz ohne Knoten ist die glatteste Glocke, die die Mulde zulässt.
```
Proposed:
```tex
Der Grundzustand ganz ohne Knoten ist die glatteste Glocke, die in der Mulde möglich ist.
```
Reason: "die die Mulde zulässt": either "die" can be subject.

**F116** · Where: ch15_03.tex:331–333 · Severity: suggestion · Pattern: B
Now:
```tex
Die
Wahrscheinlichkeitsdichte $|\psi_v|^2$, ein Produkt zweier gerader oder zweier ungerader Funktionen,
ist in jedem Niveau gerade, also ist $x|\psi_v|^2$ ungerade, und die mittlere Auslenkung
```
Proposed:
```tex
Die
Wahrscheinlichkeitsdichte $|\psi_v|^2$ ist als Produkt zweier gerader oder zweier ungerader
Funktionen in jedem Niveau gerade. Also ist $x|\psi_v|^2$ ungerade, und die mittlere Auslenkung
```
Reason: apposition between subject and verb, then ", also …, und" in one 45-word sentence.

**F117** · Where: ch15_03.tex:340–342 · Severity: should-fix · Pattern: B
Now:
```tex
Jede Wellenfunktion in Abbildung~\ref{fig-ch15-osc-levels} setzt sich über die Parabel hinaus fort,
wohin eine klassische Feder derselben Energie nicht gelangen kann, in den klassisch verbotenen Bereich
aus Abschnitt~\ref{sec-ch15-tunneling}.
```
Proposed:
```tex
Jede Wellenfunktion in Abbildung~\ref{fig-ch15-osc-levels} setzt sich über die Parabel hinaus in den
klassisch verbotenen Bereich aus Abschnitt~\ref{sec-ch15-tunneling} fort, in den eine klassische
Feder derselben Energie nicht gelangen kann.
```
Reason: the destination trails after a "wohin" clause as a second, unattached direction.

**F118** · Where: ch15_03.tex:349–351 · Severity: suggestion · Pattern: E
Now:
```tex
Im Grundzustand folgt die Wahrscheinlichkeit, den Oszillator jenseits seiner Umkehrpunkte
anzutreffen, also bei $|y|>1$, aus der oben gefundenen Dichte $\pi^{-1/2}\mathrm{e}^{-y^2}$ pro Einheit
von $y$.
```
Proposed:
```tex
Aus der oben gefundenen Dichte $\pi^{-1/2}\mathrm{e}^{-y^2}$ pro Einheit von $y$ folgt die
Wahrscheinlichkeit, den Oszillator im Grundzustand jenseits seiner Umkehrpunkte anzutreffen, also
bei $|y|>1$.
```
Reason: theme–rheme: the known density first, the new probability last.

**F119** · Where: ch15_03.tex:391–393 · Severity: should-fix · Pattern: B
Now:
```tex
Zu diesen Konstanten gehört die harmonische Wellenzahl $\tilde\nu$ jedes zweiatomigen Moleküls
in reziproken Zentimetern (Abschnitt~\ref{sec-ch13-waves}), der Wert, der die Parabel am Boden seiner
Mulde beschreibt.
```
Proposed:
```tex
Zu diesen Konstanten gehört die harmonische Wellenzahl $\tilde\nu$ jedes zweiatomigen Moleküls
in reziproken Zentimetern (Abschnitt~\ref{sec-ch13-waves}). Sie beschreibt die Parabel am Boden seiner
Mulde.
```
Reason: ", der Wert, der" is the role file's own example of a trailing apposition.

**F120** · Where: ch15_03.tex:457–459 · Severity: suggestion · Pattern: B
Now:
```tex
hat die harmonische Wellenzahl
$\val{s153-wn-co}\ \mathrm{cm^{-1}}$, mit den Atommassen $\val{s153-rm-mc}\ \mathrm{u}$ und
$\val{s153-yt-mo}\ \mathrm{u}$.
```
Proposed:
```tex
hat die harmonische Wellenzahl
$\val{s153-wn-co}\ \mathrm{cm^{-1}}$; die Atommassen betragen $\val{s153-rm-mc}\ \mathrm{u}$ und
$\val{s153-yt-mo}\ \mathrm{u}$.
```
Reason: "mit den Atommassen" trails after the value.

**F121** · Where: ch15_03.tex:464–467 · Severity: suggestion · Pattern: B
Now:
```tex
Wasserstoff hat von
allen die größte harmonische Nullpunktsenergie, $\val{s153-lad-e0m3}\ \mathrm{kJ\,mol^{-1}}$, weil
seine reduzierte Masse die kleinste ist. Iod hat die kleinste, $\val{s153-i2-e0p}\ \mathrm{kJ\,mol^{-1}}$,
weil
```
Proposed:
```tex
Wasserstoff hat von
allen die größte harmonische Nullpunktsenergie ($\val{s153-lad-e0m3}\ \mathrm{kJ\,mol^{-1}}$), weil
seine reduzierte Masse die kleinste ist. Iod hat die kleinste ($\val{s153-i2-e0p}\ \mathrm{kJ\,mol^{-1}}$),
weil
```
Reason: values in commas before "weil" read as the start of a list.

**F122** · Where: ch15_03.tex:506–507 · Severity: suggestion · Pattern: B
Now:
```tex
und behalten ihre Nullpunktsenergie, bei
Raumtemperatur dieselbe wie am absoluten Nullpunkt.
```
Proposed:
```tex
und behalten ihre Nullpunktsenergie, die bei
Raumtemperatur dieselbe ist wie am absoluten Nullpunkt.
```
Reason: verbless trailing apposition.

**F123** · Where: ch15_03.tex:509–510 · Severity: suggestion · Pattern: E
Now:
```tex
Stickstoff mit einem Verhältnis von \val{s153-tab-n2-r} erklärt, was Abschnitt~\ref{sec-ch02-heatcap}
gefunden hat, dass nämlich seine steife Bindung nahe Raumtemperatur kaum Energie aufnimmt.
```
Proposed:
```tex
Das Verhältnis von \val{s153-tab-n2-r} für Stickstoff erklärt einen Befund aus
Abschnitt~\ref{sec-ch02-heatcap}: Die steife Bindung des Stickstoffs nimmt nahe Raumtemperatur kaum
Energie auf.
```
Reason: "Stickstoff … erklärt, was …, dass nämlich" renders "Nitrogen explains what … found, that"; the ratio is what explains.

**F124** · Where: ch15_03.tex:512–514 · Severity: suggestion · Pattern: E
Now:
```tex
Die Atome eines
Kristalls schwingen am absoluten Nullpunkt weiter um ihre Gitterplätze, wie
Abschnitt~\ref{sec-ch04-thirdlaw} bemerkt hat, aus demselben Grund wie diese Bindungen.
```
Proposed:
```tex
Aus demselben
Grund wie diese Bindungen schwingen die Atome eines Kristalls am absoluten Nullpunkt weiter um ihre
Gitterplätze, wie Abschnitt~\ref{sec-ch04-thirdlaw} bemerkt hat.
```
Reason: the link to the preceding text ("aus demselben Grund") comes last, after the "wie" clause.

**F125** · Where: ch15_03.tex:524–526 · Severity: should-fix · Pattern: B
Now:
```tex
Sie betragen $\val{s153-tab-h2-kf}$ und $\val{s153-tab-d2-kf}\ \mathrm{N\,m^{-1}}$, ein
Unterschied von \val{s153-hd-kfpct}\,\%, und die beiden gemessenen Gleichgewichtsbindungslängen,
\val{s153-hd-re-h2} und \SI{\val{s153-hd-re-d2}}{\pico\metre}, stimmen ebenso gut überein.
```
Proposed:
```tex
Sie betragen $\val{s153-tab-h2-kf}$ und $\val{s153-tab-d2-kf}\ \mathrm{N\,m^{-1}}$ und unterscheiden
sich damit um \val{s153-hd-kfpct}\,\%. Ebenso gut stimmen die beiden gemessenen
Gleichgewichtsbindungslängen von \val{s153-hd-re-h2} und \SI{\val{s153-hd-re-d2}}{\pico\metre} überein.
```
Reason: two value appositions, the second between subject and verb, in an ", und" chain.

**F126** · Where: ch15_03.tex:530–532 · Severity: suggestion · Pattern: B
Now:
```tex
in
guter Übereinstimmung mit dem Verhältnis der gemessenen harmonischen Wellenzahlen,
\val{s153-hd-wnratio}.
```
Proposed:
```tex
in
guter Übereinstimmung mit dem gemessenen Verhältnis \val{s153-hd-wnratio} der harmonischen
Wellenzahlen.
```
Reason: the value trails as a comma apposition at the end (§3c).

**F127** · Where: ch15_03.tex:532–534 · Severity: suggestion · Pattern: B
Now:
```tex
und seine
Nullpunktsenergie, $\val{s153-tab-d2-e0}\ \mathrm{kJ\,mol^{-1}}$, liegt
$\val{s153-hd-dzpe}\ \mathrm{kJ\,mol^{-1}}$ unter der von $\mathrm{H_2}$.
```
Proposed:
```tex
und seine
Nullpunktsenergie von $\val{s153-tab-d2-e0}\ \mathrm{kJ\,mol^{-1}}$ liegt um
$\val{s153-hd-dzpe}\ \mathrm{kJ\,mol^{-1}}$ unter der von $\mathrm{H_2}$.
```
Reason: two values separated only by "liegt" (§3a); "von" and "um" tell them apart.

**F128** · Where: ch15_03.tex:539–540 · Severity: suggestion · Pattern: B
Now:
```tex
Deuterium schwingt demnach langsamer und mit einer engeren Verteilung
der Bindungslängen, in einer Bindung, die genauso steif ist.
```
Proposed:
```tex
Deuterium schwingt demnach in einer genauso steifen Bindung langsamer
und mit einer engeren Verteilung der Bindungslängen.
```
Reason: the point "in einer Bindung, die genauso steif ist" trails as an afterthought.

**F129** · Where: ch15_03.tex:546–547 · Severity: suggestion · Pattern: E
Now:
```tex
solange sie nicht wie
in Beispiel~\ref{ex-ch15-osc-hcl} mit der reduzierten Masse verknüpft wird, denn die Frequenz ist
```
Proposed:
```tex
solange die Frequenz nicht wie
in Beispiel~\ref{ex-ch15-osc-hcl} mit der reduzierten Masse verknüpft wird, denn sie ist
```
Reason: "sie" first points to the nearer "Steifigkeit" or "Bindung"; naming the frequency once, early, removes the doubt.

### ch15_03_practice.tex

**F130** · Where: ch15_03_practice.tex:7–8 · Severity: should-fix · Pattern: C
Now:
```tex
und geben Sie an, ob die Streuung für $\mathrm{H_2}$ oder für
$\mathrm{D_2}$ breiter ist, die dieselbe Kraftkonstante haben.}
```
Proposed:
```tex
und geben Sie an, ob die Streuung für $\mathrm{H_2}$ oder für
$\mathrm{D_2}$ breiter ist. Beide Moleküle haben dieselbe Kraftkonstante.}
```
Reason: the relative clause stands after the verb, far from "H₂ … D₂", and first seems to refer to "Streuung".

**F131** · Where: ch15_03_practice.tex:10 · Severity: suggestion · Pattern: B
Now:
```tex
Parabel, deren Kraftkonstante die zweite Ableitung an dieser Stelle ist, $k_\mathrm{f}=V''(r_\mathrm{e})$.
```
Proposed:
```tex
Parabel, deren Kraftkonstante $k_\mathrm{f}=V''(r_\mathrm{e})$ die zweite Ableitung an dieser Stelle ist.
```
Reason: the formula names "Kraftkonstante" and belongs at it (§3c).

**F132** · Where: ch15_03_practice.tex:24–25 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Sagen Sie seine harmonische Wellenzahl aus der von $\mathrm{H^{35}Cl}$,
$\val{s153-wn-hcl}\ \mathrm{cm^{-1}}$, und dessen reduzierter Masse
```
Proposed:
```tex
(b) Sagen Sie seine harmonische Wellenzahl aus der von $\mathrm{H^{35}Cl}$
($\val{s153-wn-hcl}\ \mathrm{cm^{-1}}$) und dessen reduzierter Masse
```
Reason: a formula and a value side by side with only a comma between (§3a), inside a separable-verb bracket.

**F133** · Where: ch15_03_practice.tex:33–34 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Berechnen Sie den
Umkehrpunkt des Quantengrundzustands, $(\hbar/(\mu\omega))^{1/2}$, und vergleichen Sie.
```
Proposed:
```tex
(b) Berechnen Sie den
Umkehrpunkt $(\hbar/(\mu\omega))^{1/2}$ des Quantengrundzustands, und vergleichen Sie.
```
Reason: OS's P4 pattern: the formula belongs right after "Umkehrpunkt".

**F134** · Where: ch15_03_practice.tex:47–48 · Severity: should-fix · Pattern: B
Now:
```tex
warum Stöße bei Raumtemperatur die Schwingung von Iod anregen, die von Sauerstoff aber kaum, dem
Molekül in Tabelle~\ref{tab-ch15-osc-molecules} mit der nächstkleineren Stufe.}
```
Proposed:
```tex
warum Stöße bei Raumtemperatur die Schwingung von Iod anregen, die von Sauerstoff aber kaum.
Sauerstoff ist das Molekül in Tabelle~\ref{tab-ch15-osc-molecules} mit der nächstkleineren Stufe.}
```
Reason: the dative apposition "dem Molekül …" has no dative noun to attach to ("von Sauerstoff").

**F135** · Where: ch15_03_practice.tex:54–55 · Severity: should-fix · Pattern: E
Now:
```tex
Zeigen Sie ohne Auswertung eines Integrals mit der
Parität der Wellenfunktionen,
```
Proposed:
```tex
Zeigen Sie mit der Parität der
Wellenfunktionen und ohne ein Integral auszuwerten,
```
Reason: "eines Integrals mit der Parität" reads as an integral with the parity.

**F136** · Where: ch15_03_practice.tex:65–66 · Severity: suggestion · Pattern: B
Now:
```tex
wir hier $a$
nennen, mit $a^2=\hbar/(2\mu\omega)$; \ref{prc-ch14-ope-gauss} hat gezeigt, dass
```
Proposed:
```tex
wir hier $a$
nennen; dabei ist $a^2=\hbar/(2\mu\omega)$. \ref{prc-ch14-ope-gauss} hat gezeigt, dass
```
Reason: "mit"-tail after the verb at the end of a relative clause.

### ch15_03_solutions.tex

**F137** · Where: ch15_03_solutions.tex:4–6 · Severity: suggestion · Pattern: C
Now:
```tex
eine zeitlich unveränderliche
Wahrscheinlichkeitsdichte, die sich über einen durch den Umkehrpunkt $(\hbar/(\mu\omega))^{1/2}$
festgelegten Bereich um $r_\mathrm{e}$ verteilt.
```
Proposed:
```tex
eine zeitlich unveränderliche
Wahrscheinlichkeitsdichte, die sich über einen Bereich um $r_\mathrm{e}$ verteilt; dessen Größe legt
der Umkehrpunkt $(\hbar/(\mu\omega))^{1/2}$ fest.
```
Reason: a participle chain with a formula piles up before "Bereich".

**F138** · Where: ch15_03_solutions.tex:97–99 · Severity: suggestion · Pattern: B
Now:
```tex
Die Raumtemperatur,
\SI{\val{s153-T}}{\kelvin}, liegt nahe am Wert für Iod, eine Stufe ist also nur
\val{s153-p4-ratio}-mal so groß wie $k_\mathrm{B}T$,
```
Proposed:
```tex
Die Raumtemperatur von
\SI{\val{s153-T}}{\kelvin} liegt nahe am Wert für Iod; eine Stufe ist also nur
\val{s153-p4-ratio}-mal so groß wie $k_\mathrm{B}T$,
```
Reason: comma apposition of a value between subject and verb, then a comma splice.

**F139** · Where: ch15_03_solutions.tex:115–116 · Severity: suggestion · Pattern: B
Now:
```tex
macht der Faktor $2v+1=3$ den Umkehrpunkt $3^{1/2}$-mal so groß, \SI{\val{s153-p5-x1}}{\pico\metre}
oder \val{s153-p5-f1}\,\% der Bindungslänge.}
```
Proposed:
```tex
macht der Faktor $2v+1=3$ den Umkehrpunkt $3^{1/2}$-mal so groß. Der Umkehrpunkt liegt dann bei
\SI{\val{s153-p5-x1}}{\pico\metre} oder \val{s153-p5-f1}\,\% der Bindungslänge.}
```
Reason: the result trails as a verbless apposition after "so groß".

## Counts

139 flags: 42 should-fix, 97 suggestions. Every **Now** is an exact, unique substring of its file; every **Proposed**
keeps the same `\val`, `\SI`, `\ref`, `\term`, `\label`, `\index` and `\step` tokens and the same number of `$`
signs, and adds no digit (script check, 2026-11-24).

| Pattern | should-fix | suggestion | total |
| --- | ---: | ---: | ---: |
| A ", und" chains | 6 | 9 | 15 |
| B trailing appositions, formulas or values after the verb (§3c) | 15 | 60 | 75 |
| C nested or ambiguous relative clauses, "die die", participle chains | 15 | 3 | 18 |
| D calques | 2 | 13 | 15 |
| E English information order | 4 | 8 | 12 |
| F same stem or word twice | 0 | 2 | 2 |
| G nominal style | 0 | 2 | 2 |
| **total** | **42** | **97** | **139** |

| File | should-fix | suggestion | paragraphs |
| --- | ---: | ---: | ---: |
| ch15_opener.tex | 0 | 0 | 1 |
| ch15_01.tex | 13 | 30 | 41 |
| ch15_01_practice.tex | 1 | 3 | 11 |
| ch15_01_solutions.tex | 1 | 2 | 11 |
| ch15_02.tex | 11 | 29 | 49 |
| ch15_02_practice.tex | 1 | 4 | 9 |
| ch15_02_solutions.tex | 2 | 2 | 9 |
| ch15_03.tex | 10 | 20 | 45 |
| ch15_03_practice.tex | 3 | 4 | 11 |
| ch15_03_solutions.tex | 0 | 3 | 11 |

Paragraphs with at least one should-fix: 40 of 198, or 20 %. (Paragraphs counted by script: blank-line blocks of the
section files, with figures, tables and display blocks counted as one block each, and one paragraph per practice item
and per solution.)

Ambiguous relative pronouns in the current text (OS's pilot lesson): fourteen places, all flagged should-fix: "die
die" or "das das" in F45, F48, F64, F85, F91, F113, F114, F115; a "die" or "es" that can be subject or object in F6,
F65, F98, F107, F111, F102. None of the proposals leaves such a pronoun.

## Verdict

To a German professor, Chapter 15 reads as correct, well-informed German with the right terms throughout; the
physics is never in doubt. What marks it as a translation is the English habit of hanging formulas, values and
explanatory nouns after the verb as comma appositions (more than half the flags), plus a cluster of "die die"
relative clauses and long ", und" chains in the explanatory paragraphs of 15.1 and 15.2. One paragraph in five
needs a should-fix; most fixes are local (parentheses, a colon, a split sentence) and the opener and most solutions
read well as they are.

## For OS

The meaning of every flag was checked against `book/src/ch15*.tex`; none is unconfirmed. Two proposals shift a
nuance and deserve a look:

1. **F96** (solution to `prc-ch15-tun-rect`, part c, rectangle with sides 1:2): the English "an arithmetic coincidence of the side ratio, an accidental
   degeneracy" says "Zufall" twice. The proposal ("folgt allein aus der Arithmetik des Seitenverhältnisses; sie ist
   eine zufällige Entartung") keeps "accidental" only once; if OS prefers to keep "Zufall", the alternative is
   "Die Gleichheit ist ein Zufall der Arithmetik; man nennt sie eine zufällige Entartung".
2. **F61** (15.2, linear combinations): the English "each multiplied by a constant" becomes "wobei jede Lösung vorher
   mit einer Konstante multipliziert sein darf". The statement is the same, but "darf" makes the constant an
   allowance rather than part of the description.
