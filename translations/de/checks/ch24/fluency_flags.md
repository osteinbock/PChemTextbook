# Fluency flags, Chapter 24 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, version 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`)
- Date: 2026-11-24
- Rules read in full: `translations/de/agents/checker_fluency_de.md`, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/spec/termbase_de_book.md`, CLAUDE.md rules 1–3;
  also `translations/de/checks/ch10/fluency_sample_os.md` (pronoun rule) and `translations/de/checks/ch10/fluency_flags.md`
  (format)
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch24_opener.tex`,
  `ch24_01.tex` … `ch24_03.tex`, `ch24_01_practice.tex` … `ch24_03_practice.tex`, `ch24_01_solutions.tex` …
  `ch24_03_solutions.tex`; English counterparts in `book/src/`. `ch24_02.tex` and `ch24_03.tex` carried uncommitted
  edits (decisions agent) when read; the flags quote the files as found.
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks
  (all Chapter 24 files are LF), so each **Now** is an exact, unique substring of its file (checked by script). Every
  macro, `\val`, `\SI`, `\ref`, `\label`, `\term` and number is kept; no number is typed.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains, ambiguous relative pronouns; (D) calques; (E) English
  information order, including personal pronouns with two possible referents; (F) the same stem twice; (G) nominal
  style.

## Flags

### ch24_opener.tex

**F1** · Where: ch24_opener.tex:8–9 · Severity: suggestion · Pattern: E
Now:
```tex
Auskunft, und in einem MRT-Gerät bildet er die Organe eines lebenden Körpers ab. Dieselbe Physik, mit
Elektronenspins anstelle von Kernspins, weist Radikale nach.}%
```
Proposed:
```tex
Auskunft, und in einem MRT-Gerät bildet er die Organe eines lebenden Körpers ab. Mit
Elektronenspins anstelle von Kernspins weist dieselbe Physik Radikale nach.}%
```
Reason: the comma insertion between subject and verb is the English apposition; German fronts the condition.

### ch24_01.tex

**F2** · Where: ch24_01.tex:27–29 · Severity: should-fix · Pattern: B
Now:
```tex
Viele Kerne tragen einen eigenen Drehimpuls, den \term{Kernspin}, der den Regeln des Elektronenspins
aus Abschnitt~\ref{sec-ch17-spin} folgt, mit der \term{Kernspinquantenzahl} $I$ anstelle von $s$ und
$m_I$ anstelle von $m_s$.
```
Proposed:
```tex
Viele Kerne tragen einen eigenen Drehimpuls, den \term{Kernspin}. Er folgt den Regeln des Elektronenspins
aus Abschnitt~\ref{sec-ch17-spin}; an die Stelle von $s$ tritt die \term{Kernspinquantenzahl} $I$,
an die Stelle von $m_s$ die Quantenzahl $m_I$.
```
Reason: apposition, relative clause and a "mit" tail after its verb stack three layers on the first definition.

**F3** · Where: ch24_01.tex:37 · Severity: suggestion · Pattern: B
Now:
```tex
Deuterium, $\isotope{2}{H}$, und $\isotope{14}{N}$ haben
```
Proposed:
```tex
Deuterium ($\isotope{2}{H}$) und $\isotope{14}{N}$ haben
```
Reason: with the comma apposition the subject first reads as a list of three.

**F4** · Where: ch24_01.tex:57–58 · Severity: should-fix · Pattern: E
Now:
```tex
Ein Kern folgt der Ringregel nicht, und das Elektron auch nicht, dessen Spinmoment etwa doppelt so
groß ist wie der Wert des Rings (Abschnitt~\ref{sec-ch17-spin}).
```
Proposed:
```tex
Weder ein Kern noch das Elektron folgt der Ringregel; das Spinmoment des Elektrons ist etwa doppelt so
groß wie der Wert des Rings (Abschnitt~\ref{sec-ch17-spin}).
```
Reason: "und das Elektron auch nicht, dessen …" is an English afterthought; the relative clause carries the fact.

**F5** · Where: ch24_01.tex:63–64 · Severity: suggestion · Pattern: B
Now:
```tex
Tabellen der Kerne geben diese Komponente,
$g_\mathrm{N}\mu_\mathrm{N}I$, in Einheiten von $\mu_\mathrm{N}$ als Moment des Kerns an;
```
Proposed:
```tex
Tabellen der Kerne geben diese Komponente
$g_\mathrm{N}\mu_\mathrm{N}I$ in Einheiten von $\mu_\mathrm{N}$ als Moment des Kerns an;
```
Reason: a formula that names its noun needs no commas in German (§3c).

**F6** · Where: ch24_01.tex:75–77 · Severity: should-fix · Pattern: B
Now:
```tex
$\gamma={\val{s241-gammap-m}\times10^{\val{s241-gammap-e}}}\ \mathrm{rad\,s^{-1}\,T^{-1}}$, oder, in
Umläufen statt im Bogenmaß gezählt, $\gamma/(2\pi)=\val{s241-gammap-2pi}\ \mathrm{MHz\,T^{-1}}$, beide
auf fünf signifikante Stellen, weil die daraus berechneten Frequenzen vier brauchen.
```
Proposed:
```tex
$\gamma={\val{s241-gammap-m}\times10^{\val{s241-gammap-e}}}\ \mathrm{rad\,s^{-1}\,T^{-1}}$; in
Umläufen statt im Bogenmaß gezählt, ist $\gamma/(2\pi)=\val{s241-gammap-2pi}\ \mathrm{MHz\,T^{-1}}$. Beide
Werte sind auf fünf signifikante Stellen angegeben, weil die daraus berechneten Frequenzen vier brauchen.
```
Reason: "oder, in …, …, beide auf …" hangs three tails on one verb.

**F7** · Where: ch24_01.tex:130–131 · Severity: suggestion · Pattern: B
Now:
```tex
und ihr Abstand,
$\Delta E=E_\beta-E_\alpha=\gamma\hbar B_0$, wächst proportional zum Feld
```
Proposed:
```tex
und ihr Abstand
$\Delta E=E_\beta-E_\alpha=\gamma\hbar B_0$ wächst proportional zum Feld
```
Reason: comma apposition of a formula at its noun (as F43 of Chapter 10).

**F8** · Where: ch24_01.tex:140–141 · Severity: suggestion · Pattern: D
Now:
```tex
Die Elektronenspinresonanz gibt den $g$-Wert des Elektrons als positive Zahl \val{s241-ge-abs} an
und überlässt das Vorzeichen diesem Bild.
```
Proposed:
```tex
Die Elektronenspinresonanz gibt den $g$-Wert des Elektrons als positive Zahl \val{s241-ge-abs} an;
das Vorzeichen ergibt sich aus diesem Bild.
```
Reason: "überlässt das Vorzeichen diesem Bild" renders "leaves the sign to this picture".

**F9** · Where: ch24_01.tex:155–156 · Severity: suggestion · Pattern: B
Now:
```tex
\end{equation}
mit dem Betrag von $\gamma$, wenn $\gamma$ negativ ist.
```
Proposed:
```tex
\end{equation}
wobei für negatives $\gamma$ dessen Betrag einzusetzen ist.
```
Reason: the condition trails after the display as an English "with" phrase.

**F10** · Where: ch24_01.tex:189–190 · Severity: should-fix · Pattern: B
Now:
```tex
Sein Betrag,
$\mu B_0\sin\theta$ für einen Winkel $\theta$ zwischen Moment und Feld, verschwindet,
```
Proposed:
```tex
Sein Betrag
$\mu B_0\sin\theta$ (mit dem Winkel $\theta$ zwischen Moment und Feld) verschwindet,
```
Reason: formula plus "für" phrase between subject and verb; the reader loses "Sein Betrag".

**F11** · Where: ch24_01.tex:220–221 · Severity: suggestion · Pattern: B
Now:
```tex
mit $\omega=2\pi\nu$. Dies ist die \term{Larmor-Frequenz}, und sie ist genau die Resonanzfrequenz
aus Gl.~\ref{eq-ch24-nuc-resonance}.
```
Proposed:
```tex
wobei $\omega=2\pi\nu$ ist. Dies ist die \term{Larmor-Frequenz}; sie stimmt genau mit der Resonanzfrequenz
aus Gl.~\ref{eq-ch24-nuc-resonance} überein.
```
Reason: "mit der Kreisfrequenz [display] mit ω = 2πν" repeats "mit" across the display with two meanings.

**F12** · Where: ch24_01.tex:226–227 · Severity: suggestion · Pattern: C
Now:
```tex
und ein auf eine von ihnen abgestimmtes Spektrometer sieht die
anderen nicht.
```
Proposed:
```tex
und ein Spektrometer, das auf eine von ihnen abgestimmt ist, sieht die
anderen nicht.
```
Reason: participle phrase piled before the noun.

**F13** · Where: ch24_01.tex:237–240 · Severity: suggestion · Pattern: B
Now:
```tex
Das mittlere Moment der Überlagerung ist also ein Pfeil,
der genauso um das Feld präzediert wie das klassische Moment, und zwar mit der Frequenz
$(E_\beta-E_\alpha)/h$, mit der sich die Wahrscheinlichkeitsdichte jeder Überlagerung zweier Niveaus
ändert.
```
Proposed:
```tex
Das mittlere Moment der Überlagerung ist also ein Pfeil,
der genauso um das Feld präzediert wie das klassische Moment. Seine Frequenz ist
$(E_\beta-E_\alpha)/h$; mit dieser Frequenz ändert sich die Wahrscheinlichkeitsdichte jeder Überlagerung zweier Niveaus.
```
Reason: "und zwar mit …, mit der …" adds two tails after the comparison; the second fact deserves its own clause.

**F14** · Where: ch24_01.tex:244–246 · Severity: should-fix · Pattern: E
Now:
```tex
so behält es seine Lage relativ zum präzedierenden Moment und
stößt es Umlauf für Umlauf in dieselbe Richtung; dabei kippt es das Moment stetig von $\alpha$ in
Richtung $\beta$, so wie Anstöße im Takt einer Schaukel deren Bewegung aufschaukeln.
```
Proposed:
```tex
so behält es seine Lage relativ zum präzedierenden Moment und
stößt dieses Umlauf für Umlauf in dieselbe Richtung. Dabei kippt das Feld das Moment stetig von $\alpha$ in
Richtung $\beta$, so wie Anstöße im Takt einer Schaukel deren Ausschlag vergrößern.
```
Reason: three "es" for two referents (field, moment); "stößt es" first reads as the field again. "Schaukel … aufschaukeln" repeats the stem (F).

**F15** · Where: ch24_01.tex:250–252 · Severity: should-fix · Pattern: C
Now:
```tex
Vor \val{s241-lb-year} wurden Kernmomente in Rabis Molekularstrahlen gemessen, die Moleküle im Vakuum
durch Magnete schickten, ähnlich wie Stern und Gerlach Silberatome hindurchgeschickt hatten
(Abschnitt~\ref{sec-ch17-spin}).
```
Proposed:
```tex
Vor \val{s241-lb-year} wurden Kernmomente in Rabis Molekularstrahlen gemessen. Darin flogen Moleküle im Vakuum
durch Magnete, ähnlich wie zuvor bei Stern und Gerlach die Silberatome
(Abschnitt~\ref{sec-ch17-spin}).
```
Reason: "die Moleküle" is read first as article and noun, so the relative clause is misparsed (subject or object).

**F16** · Where: ch24_01.tex:273–275 · Severity: suggestion · Pattern: B
Now:
```tex
Der
nächste Term der Taylor-Reihe (Gl.~\ref{eq-ch00-est-taylor}), $x^2/2$, misst den Fehler, der weit
kleiner ist als $x$ selbst.
```
Proposed:
```tex
Der
nächste Term $x^2/2$ der Taylor-Reihe (Gl.~\ref{eq-ch00-est-taylor}) misst den Fehler; dieser ist weit
kleiner als $x$ selbst.
```
Reason: §3c (formula after the reference); the relative "der" can point to "Term" or "Fehler".

**F17** · Where: ch24_01.tex:284 · Severity: suggestion · Pattern: B
Now:
```tex
der Kerne einer Art, $N_\alpha\approx N/2$.
```
Proposed:
```tex
der Kerne einer Art, also $N_\alpha\approx N/2$.
```
Reason: the formula is a conclusion, not an apposition; it needs a link word.

**F18** · Where: ch24_01.tex:296–298 · Severity: suggestion · Pattern: B
Now:
```tex
Damit ergibt
Gl.~\ref{eq-ch24-nuc-excess} den Wert ${\val{s241-exc-m}\times10^{\val{s241-exc-e}}}$, die
\val{s241-exc-ppm} Protonen pro Million aus dem ersten Absatz.
```
Proposed:
```tex
Damit ergibt
Gl.~\ref{eq-ch24-nuc-excess} den Wert ${\val{s241-exc-m}\times10^{\val{s241-exc-e}}}$; das sind die
\val{s241-exc-ppm} Protonen pro Million aus dem ersten Absatz.
```
Reason: plural apposition to a singular "den Wert".

**F19** · Where: ch24_01.tex:299–300 · Severity: should-fix · Pattern: B
Now:
```tex
\val{s241-Nb-mil} in $\beta$, eine weit gleichmäßigere
Aufteilung als bei elektronischen Niveaus, bei denen fast jedes Molekül im unteren Niveau ist.
```
Proposed:
```tex
\val{s241-Nb-mil} in $\beta$. Diese Aufteilung ist weit gleichmäßiger
als bei elektronischen Niveaus, bei denen fast jedes Molekül im unteren Niveau ist.
```
Reason: ", eine … Aufteilung als …" is the trailing apposition the role file names.

**F20** · Where: ch24_01.tex:332–333 · Severity: suggestion · Pattern: G
Now:
```tex
; die Division
durch $2\pi$ zählt Umläufe statt Bogenmaß
```
Proposed:
```tex
; mit dem Teilen
durch $2\pi$ zählen wir Umläufe statt Bogenmaß
```
Reason: a nominalized operation as the subject that "counts".

**F21** · Where: ch24_01.tex:356–357 · Severity: should-fix · Pattern: B
Now:
```tex
${}={\val{s241-ex-nexc-m}\times10^{\val{s241-ex-nexc-e}}}$ im Überschuss sind, eine riesige Zahl, die
dennoch nur \val{s241-ex-ppm} auf jede Million Protonen ausmacht.
```
Proposed:
```tex
${}={\val{s241-ex-nexc-m}\times10^{\val{s241-ex-nexc-e}}}$ im Überschuss sind. Das ist eine riesige Zahl, und
doch macht sie nur \val{s241-ex-ppm} auf jede Million Protonen aus.
```
Reason: ", eine riesige Zahl, die" after a relative clause with a formula; the point gets lost.

**F22** · Where: ch24_01.tex:358–359 · Severity: suggestion · Pattern: B
Now:
```tex
ist der Überschuss um das Verhältnis der Felder größer, den Faktor
\val{s241-ex-B-ratio}.
```
Proposed:
```tex
ist der Überschuss um das Verhältnis der Felder größer, also um den Faktor
\val{s241-ex-B-ratio}.
```
Reason: accusative apposition without its preposition.

**F23** · Where: ch24_01.tex:371–372 · Severity: suggestion · Pattern: D
Now:
```tex
Das Feld verschiebt nur die Wahrscheinlichkeiten, um den
Überschuss von \val{s241-exc-ppm} pro Million bei \SI{\val{s241-B}}{\tesla}.
```
Proposed:
```tex
Das Feld verschiebt nur die Wahrscheinlichkeiten; bei \SI{\val{s241-B}}{\tesla} ergibt das den
Überschuss von \val{s241-exc-ppm} pro Million.
```
Reason: "verschiebt …, um den Überschuss" renders "tilts the odds, by the excess"; "um" first reads as a purpose clause.

**F24** · Where: ch24_01.tex:374–376 · Severity: suggestion · Pattern: C
Now:
```tex
Im
klassischen Bild, das das mittlere Moment von Spins in Überlagerungen von $\alpha$ und $\beta$
beschreibt, präzediert jedes Moment
```
Proposed:
```tex
Das
klassische Bild beschreibt das mittlere Moment von Spins in Überlagerungen von $\alpha$ und $\beta$.
Darin präzediert jedes Moment
```
Reason: "das das" opens a 45-word sentence whose main clause starts only after the relative clause.

**F25** · Where: ch24_01.tex:377–379 · Severity: should-fix · Pattern: B
Now:
```tex
Nur
der kleine Überschuss entlang des Feldes bleibt übrig, als Nettomoment der ganzen Probe entlang
$\vect{B}_0$, und dieses Nettomoment
```
Proposed:
```tex
Übrig
bleibt nur der kleine Überschuss entlang des Feldes. Er bildet das Nettomoment der ganzen Probe entlang
$\vect{B}_0$, und dieses Nettomoment
```
Reason: ", als Nettomoment …" trails after the verb particle as in the English.

### ch24_01_practice.tex

**F26** · Where: ch24_01_practice.tex:37–38 · Severity: should-fix · Pattern: B
Now:
```tex
Vergleichen Sie die größten $z$-Komponenten zweier Momente, die
des Protons, $g_\mathrm{N}\mu_\mathrm{N}/2$, und die des Elektrons, $|g_\mathrm{e}|\mu_\mathrm{B}/2$.
```
Proposed:
```tex
Vergleichen Sie die größten $z$-Komponenten zweier Momente: die
des Protons ($g_\mathrm{N}\mu_\mathrm{N}/2$) und die des Elektrons ($|g_\mathrm{e}|\mu_\mathrm{B}/2$).
```
Reason: "Momente, die" reads as a relative pronoun until "des Protons"; four commas in one line.

**F27** · Where: ch24_01_practice.tex:68–69 · Severity: suggestion · Pattern: C
Now:
```tex
aus Zellen, die auf mit $\isotope{13}{C}$ angereicherten
Nährmedien wachsen.
```
Proposed:
```tex
aus Zellen, die auf $\isotope{13}{C}$-angereicherten
Nährmedien wachsen.
```
Reason: "auf mit" stacks two prepositions before a participle phrase.

### ch24_01_solutions.tex

**F28** · Where: ch24_01_solutions.tex:55–56 · Severity: suggestion · Pattern: B
Now:
```tex
im Überschuss, eine große Zahl selbst in
einem so kleinen Volumen.
```
Proposed:
```tex
im Überschuss. Das ist selbst in
einem so kleinen Volumen eine große Zahl.
```
Reason: trailing apposition after a chain of formulas.

**F29** · Where: ch24_01_solutions.tex:70–71 · Severity: suggestion · Pattern: E
Now:
```tex
während $\isotope{12}{C}$ und
$\isotope{16}{O}$ den Wert $I=0$ haben, ein einziges Niveau und kein Signal.
```
Proposed:
```tex
während $\isotope{12}{C}$ und
$\isotope{16}{O}$ den Wert $I=0$, ein einziges Niveau und kein Signal haben.
```
Reason: two of three objects trail after the verb.

**F30** · Where: ch24_01_solutions.tex:117 · Severity: suggestion · Pattern: B
Now:
```tex
gelten, wenn $\omega=\gamma B_0$ ist, die Larmor-Kreisfrequenz.
```
Proposed:
```tex
gelten, wenn $\omega=\gamma B_0$ ist, also gleich der Larmor-Kreisfrequenz.
```
Reason: nominative apposition after "ist" without a link.

**F31** · Where: ch24_01_solutions.tex:133–134 · Severity: suggestion · Pattern: B
Now:
```tex
den Wert \val{s241-c3-F}, nahe am
Proton selbst.
```
Proposed:
```tex
den Wert \val{s241-c3-F}; das liegt nahe am
Wert des Protons selbst.
```
Reason: the apposition compares a ratio with a particle.

### ch24_02.tex

**F32** · Where: ch24_02.tex:8–10 · Severity: should-fix · Pattern: B
Now:
```tex
Das Protonen-NMR-Spektrum von Ethanol, $\mathrm{CH_3CH_2OH}$, gelöst in deuteriertem Chloroform,
$\mathrm{CDCl_3}$, hat drei Signale, deren Flächen im Verhältnis \val{s242-eth-ratio} stehen, dem
Verhältnis der Protonenzahlen in der Methyl-, der Methylen- und der Hydroxylgruppe.
```
Proposed:
```tex
Das Protonen-NMR-Spektrum von Ethanol ($\mathrm{CH_3CH_2OH}$), gelöst in deuteriertem Chloroform
($\mathrm{CDCl_3}$), hat drei Signale. Ihre Flächen stehen im Verhältnis \val{s242-eth-ratio}; so verhalten sich
auch die Protonenzahlen der Methyl-, der Methylen- und der Hydroxylgruppe.
```
Reason: four commas before the verb, then a dative apposition after the relative clause; the chapter's first sentence.

**F33** · Where: ch24_02.tex:35–36 · Severity: suggestion · Pattern: D
Now:
```tex
schwächen das Feld, das er spürt, um einige zehn Millionstel, und wie stark, hängt von
der chemischen Umgebung ab.
```
Proposed:
```tex
schwächen das Feld, das er spürt, um einige zehn Millionstel, und zwar je nach
der chemischen Umgebung verschieden stark.
```
Reason: "und wie stark, hängt … ab" renders "and the amount depends on".

**F34** · Where: ch24_02.tex:39–40 · Severity: suggestion · Pattern: E
Now:
```tex
und die Art, wie die Signale verschmelzen, misst, wie schnell die Protonen
tauschen.
```
Proposed:
```tex
und die Art des Verschmelzens zeigt, wie schnell die Protonen
tauschen.
```
Reason: two clauses meet at "verschmelzen, misst, wie".

**F35** · Where: ch24_02.tex:59–61 · Severity: should-fix · Pattern: B
Now:
```tex
also \val{s242-sigw-ppm} Millionstel, ein
Wert, der aus den gemessenen gyromagnetischen Verhältnissen eines freien Protons und eines Protons in
Wasser folgt.
```
Proposed:
```tex
also \val{s242-sigw-ppm} Millionstel. Dieser
Wert folgt aus den gemessenen gyromagnetischen Verhältnissen eines freien Protons und eines Protons in
Wasser.
```
Reason: ", ein Wert, der" (the role file's own example).

**F36** · Where: ch24_02.tex:64–65 · Severity: suggestion · Pattern: B
Now:
```tex
Nach der Resonanzbedingung, Gl.~\ref{eq-ch24-nuc-resonance}, absorbiert ein Proton bei der Frequenz
$\gamma B/(2\pi)$ des Feldes, das es spürt, hier $B_\mathrm{lok}$.
```
Proposed:
```tex
Nach der Resonanzbedingung (Gl.~\ref{eq-ch24-nuc-resonance}) absorbiert ein Proton bei der Frequenz
$\gamma B/(2\pi)$ des Feldes, das es spürt; hier ist das $B_\mathrm{lok}$.
```
Reason: comma appositions at both ends of the sentence; "hier $B_\mathrm{lok}$" hangs without a verb.

**F37** · Where: ch24_02.tex:67–69 · Severity: should-fix · Pattern: B
Now:
```tex
jede Frequenz
wird daher mit der einer Referenzverbindung in derselben Probe verglichen, des Tetramethylsilans,
$\mathrm{Si(CH_3)_4}$ (TMS).
```
Proposed:
```tex
jede Frequenz
wird daher mit der einer Referenzverbindung in derselben Probe verglichen. Diese Referenz ist Tetramethylsilan,
$\mathrm{Si(CH_3)_4}$ (TMS).
```
Reason: genitive apposition after the verb, far from "einer Referenzverbindung" (§3c).

**F38** · Where: ch24_02.tex:79–81 · Severity: should-fix · Pattern: E
Now:
```tex
Der wahrscheinliche Grund ist,
dass Silicium, das weniger elektronegativ ist als Kohlenstoff, mehr Elektronendichte um sie herum
lässt.
```
Proposed:
```tex
Der wahrscheinliche Grund ist,
dass Silicium, das weniger elektronegativ ist als Kohlenstoff, mehr Elektronendichte um die TMS-Protonen herum
lässt.
```
Reason: "sie" points first to the nearest plural, the protons of the organic molecules, not to the TMS protons.

**F39** · Where: ch24_02.tex:99–100 · Severity: suggestion · Pattern: D
Now:
```tex
Proton mit großer Verschiebung ist also weniger abgeschirmt als die TMS-Protonen, oder
\term{entschirmt}.
```
Proposed:
```tex
Proton mit großer Verschiebung ist also weniger abgeschirmt als die TMS-Protonen; es ist
\term{entschirmt}.
```
Reason: ", oder entschirmt" renders the English "or" that introduces a synonym.

**F40** · Where: ch24_02.tex:108–109 · Severity: suggestion · Pattern: B
Now:
```tex
entspricht dasselbe $\delta$ einem Abstand von
\SI{\val{s242-q-hi}}{\kilo\hertz} oberhalb von TMS, doppelt so weit.
```
Proposed:
```tex
entspricht dasselbe $\delta$ einem doppelt so großen Abstand von
\SI{\val{s242-q-hi}}{\kilo\hertz} oberhalb von TMS.
```
Reason: the comparison trails as a verbless tail.

**F41** · Where: ch24_02.tex:118–120 · Severity: should-fix · Pattern: C
Now:
```tex
Ersetzen Atome oder Gruppen, die Elektronen anziehen
(Abschnitt~\ref{sec-ch19-polar}), Wasserstoffatome des Methans, so verschieben sich
```
Proposed:
```tex
Treten elektronenziehende Atome oder Gruppen
(Abschnitt~\ref{sec-ch19-polar}) an die Stelle von Wasserstoffatomen des Methans, so verschieben sich
```
Reason: "die Elektronen anziehen" can be read with "die" as object; who replaces whom becomes clear only at the end.

**F42** · Where: ch24_02.tex:157 · Severity: suggestion · Pattern: E
Now:
```tex
ist innerhalb des Rings $B_0$ entgegengerichtet
```
Proposed:
```tex
ist innerhalb des Rings dem Feld $B_0$ entgegengerichtet
```
Reason: "des Rings $B_0$" reads as a ring named $B_0$ (stil_de §3a, a noun and a symbol without a word between).

**F43** · Where: ch24_02.tex:160–162 · Severity: suggestion · Pattern: B
Now:
```tex
Es liegt von allen
am weitesten im Tieffeld, bei \val{s242-t-dmf}~ppm, entschirmt sowohl durch das Sauerstoffatom als
auch durch die $\pi$-Elektronen der Doppelbindung.
```
Proposed:
```tex
Es liegt mit \val{s242-t-dmf}~ppm von allen
am weitesten im Tieffeld; sowohl das Sauerstoffatom als
auch die $\pi$-Elektronen der Doppelbindung entschirmen es.
```
Reason: value and participle tail after the verb.

**F44** · Where: ch24_02.tex:166–167 · Severity: suggestion · Pattern: B
Now:
```tex
dessen
Spin, $\alpha$ oder $\beta$, die Spins
```
Proposed:
```tex
dessen
Spin ($\alpha$ oder $\beta$) die Spins
```
Reason: the comma apposition inside the relative clause separates subject and object.

**F45** · Where: ch24_02.tex:185–186 · Severity: suggestion · Pattern: B
Now:
```tex
und jeder Nachbar ist $\alpha$ oder
$\beta$, mit nahezu gleicher Wahrscheinlichkeit, weil der Besetzungsunterschied winzig ist.
```
Proposed:
```tex
und jeder Nachbar ist mit nahezu gleicher Wahrscheinlichkeit $\alpha$ oder
$\beta$, weil der Besetzungsunterschied winzig ist.
```
Reason: the adverbial trails after the predicate in English order.

**F46** · Where: ch24_02.tex:218–220 · Severity: should-fix · Pattern: B
Now:
```tex
Wir können Abbildung~\ref{fig-ch24-shi-ethanol}, das aus den gemessenen Verschiebungen und der
Kopplungskonstante des Ethanols berechnete Spektrum, jetzt so lesen, wie es der erste Absatz getan
hat.
```
Proposed:
```tex
Abbildung~\ref{fig-ch24-shi-ethanol} zeigt das Spektrum, das aus den gemessenen Verschiebungen und der
Kopplungskonstante des Ethanols berechnet ist. Wir können es jetzt so lesen, wie es der erste Absatz getan
hat.
```
Reason: a 14-word participle apposition between object and verb; "Abbildung … , das" also mismatches in gender.

**F47** · Where: ch24_02.tex:224 · Severity: suggestion · Pattern: B
Now:
```tex
Multiplett behält also die Fläche seiner Protonen, \val{s242-eth-2h} für das Quartett und
```
Proposed:
```tex
Multiplett behält also die Fläche seiner Protonen: \val{s242-eth-2h} für das Quartett und
```
Reason: the values answer the statement; a colon reads better than a comma apposition.

**F48** · Where: ch24_02.tex:227–228 · Severity: should-fix · Pattern: B
Now:
```tex
doch seine Linie ist einfach, und das Quartett zeigt keine Spur von ihm, ein
Rätsel, das der letzte Unterabschnitt löst.
```
Proposed:
```tex
doch seine Linie ist einfach, und das Quartett zeigt keine Spur von ihm. Dieses
Rätsel löst der letzte Unterabschnitt.
```
Reason: ", ein Rätsel, das" is a trailing apposition at the end of a three-part chain.

**F49** · Where: ch24_02.tex:247–248 · Severity: suggestion · Pattern: D
Now:
```tex
so wie die Rotation einer Methylgruppe um ihre Bindung
es für deren drei Protonen tut.
```
Proposed:
```tex
so wie die Rotation einer Methylgruppe um ihre Bindung
deren drei Protonen ineinander überführt.
```
Reason: "es … tut" renders "does for"; German repeats the verb.

**F50** · Where: ch24_02.tex:258–259 · Severity: suggestion · Pattern: B
Now:
```tex
Ist der Abstand zweier Signale in Hertz, $\Delta\nu$, nicht viel
größer als $J$
```
Proposed:
```tex
Ist der Abstand $\Delta\nu$ zweier Signale in Hertz nicht viel
größer als $J$
```
Reason: OS's P4 model: the symbol belongs right after "der Abstand".

**F51** · Where: ch24_02.tex:260–261 · Severity: suggestion · Pattern: D
Now:
```tex
Lage und Höhe der Linien folgen dann nicht mehr nach den einfachen Regeln aus
$\delta$ und $J$
```
Proposed:
```tex
Lage und Höhe der Linien ergeben sich dann nicht mehr nach den einfachen Regeln aus
$\delta$ und $J$
```
Reason: "folgen … nach den Regeln" mixes "follow from" with "nach den Regeln".

**F52** · Where: ch24_02.tex:262–265 · Severity: should-fix · Pattern: C
Now:
```tex
Weil die Verschiebungen in Hertz mit dem Feld wachsen und $J$
nicht, wird ein Spektrum, das nur deshalb zweiter Ordnung ist, weil seine Verschiebungen dicht
beieinanderliegen, bei genügend hohem Feld zu einem \term{Spektrum erster Ordnung}, also zu einem
Spektrum, das die einfachen Regeln beschreiben.
```
Proposed:
```tex
Die Verschiebungen in Hertz wachsen mit dem Feld, $J$ aber
nicht. Ist ein Spektrum nur deshalb zweiter Ordnung, weil seine Verschiebungen dicht
beieinanderliegen, so wird es bei genügend hohem Feld zu einem \term{Spektrum erster Ordnung}, also zu einem
Spektrum, für das die einfachen Regeln gelten.
```
Reason: three dependent clauses before "zu einem"; in "das die einfachen Regeln beschreiben" only the plural verb shows that "das" is the object.

**F53** · Where: ch24_02.tex:268–269 · Severity: should-fix · Pattern: B
Now:
```tex
\SI{\val{s242-eth-dnu}}{\hertz} auseinander, etwa das \val{s242-eth-dnu-J}-Fache von $J$,
ein Fall erster Ordnung mit reichlich Spielraum.
```
Proposed:
```tex
\SI{\val{s242-eth-dnu}}{\hertz} auseinander, etwa um das \val{s242-eth-dnu-J}-Fache von $J$.
Das ist ein Fall erster Ordnung mit reichlich Spielraum.
```
Reason: two appositions in a row after the verb.

**F54** · Where: ch24_02.tex:275–276 · Severity: should-fix · Pattern: B
Now:
```tex
Zwei Ester passen zu der Formel, Ethylacetat,
$\mathrm{CH_3COOCH_2CH_3}$, und Methylpropanoat, $\mathrm{CH_3CH_2COOCH_3}$.
```
Proposed:
```tex
Zu der Formel passen zwei Ester: Ethylacetat
($\mathrm{CH_3COOCH_2CH_3}$) und Methylpropanoat ($\mathrm{CH_3CH_2COOCH_3}$).
```
Reason: four commas; names and formulas read as further objects of "passen zu".

**F55** · Where: ch24_02.tex:299–301 · Severity: suggestion · Pattern: E
Now:
```tex
Sagen Sie auf dieselbe Weise das Spektrum von Methylpropanoat in $\mathrm{CDCl_3}$
voraus, mit den Flächen, den Multiplizitäten und ungefähren Verschiebungen, die Sie aus diesem
Beispiel und Tabelle~\ref{tab-ch24-shi-shifts} abschätzen.
```
Proposed:
```tex
Sagen Sie auf dieselbe Weise das Spektrum von Methylpropanoat in $\mathrm{CDCl_3}$
mit den Flächen, den Multiplizitäten und den ungefähren Verschiebungen voraus; die Verschiebungen schätzen Sie aus diesem
Beispiel und Tabelle~\ref{tab-ch24-shi-shifts} ab.
```
Reason: the verb particle "voraus" comes before the content of the request.

**F56** · Where: ch24_02.tex:311–312 · Severity: suggestion · Pattern: B
Now:
```tex
Wir betrachten den einfachsten Fall, zwei gleich
besetzte Plätze A und B,
```
Proposed:
```tex
Wir betrachten den einfachsten Fall: zwei gleich
besetzte Plätze A und B,
```
Reason: the case is announced; a colon instead of an accusative apposition.

**F57** · Where: ch24_02.tex:313–314 · Severity: suggestion · Pattern: B
Now:
```tex
Ist $k$ viel kleiner als $\Delta\nu$, der
Abstand in Hertz, den die beiden Linien ohne Austausch haben, so bleibt
```
Proposed:
```tex
Ist $k$ viel kleiner als der
Abstand $\Delta\nu$ in Hertz, den die beiden Linien ohne Austausch haben, so bleibt
```
Reason: OS's P4 model: the symbol after its noun, not the noun as an apposition to the symbol.

**F58** · Where: ch24_02.tex:344–346 · Severity: should-fix · Pattern: B
Now:
```tex
Die Gruppen tauschen die
Plätze, wenn sich das Molekül um seine C--N-Bindung dreht, eine Rotation, die bei Raumtemperatur
langsam ist.
```
Proposed:
```tex
Die Gruppen tauschen die
Plätze, wenn sich das Molekül um seine C--N-Bindung dreht; diese Rotation ist bei Raumtemperatur
langsam.
```
Reason: ", eine Rotation, die" trails after a subordinate clause.

**F59** · Where: ch24_02.tex:353–354 · Severity: suggestion · Pattern: D
Now:
```tex
weil sie
nur davon abhängt, wie $k$ im Vergleich zu $\Delta\nu$ in Hertz liegt.
```
Proposed:
```tex
weil sie
nur vom Verhältnis von $k$ zu $\Delta\nu$ in Hertz abhängt.
```
Reason: "wie $k$ im Vergleich zu … liegt" renders "how k compares with".

**F60** · Where: ch24_02.tex:356–357 · Severity: suggestion · Pattern: B
Now:
```tex
Der Kehrwert der Koaleszenz-Geschwindigkeitskonstante, beim DMF bei \SI{\val{s242-nu0}}{\mega\hertz}
etwa \SI{\val{s242-dmf-tau-s}}{\second}, legt
```
Proposed:
```tex
Der Kehrwert der Koaleszenz-Geschwindigkeitskonstante (beim DMF etwa \SI{\val{s242-dmf-tau-s}}{\second}
bei \SI{\val{s242-nu0}}{\mega\hertz}) legt
```
Reason: value apposition between subject and verb, with "beim … bei" back to back.

**F61** · Where: ch24_02.tex:360–361 · Severity: suggestion · Pattern: E
Now:
```tex
Die Koaleszenztemperatur liefert
eine Geschwindigkeitskonstante bei einer Temperatur,
```
Proposed:
```tex
Die Koaleszenztemperatur liefert
eine Geschwindigkeitskonstante bei genau einer Temperatur,
```
Reason: unstressed "bei einer Temperatur" reads as "at some temperature"; the contrast with "bei jeder" is lost.

**F62** · Where: ch24_02.tex:370–372 · Severity: suggestion · Pattern: B
Now:
```tex
wobei $J$, seine Kopplung von
\SI{\val{s242-J-oh}}{\hertz} mit den $\mathrm{CH_2}$-Protonen, jetzt die Rolle von $\Delta\nu$
spielt.
```
Proposed:
```tex
wobei seine Kopplung $J$ von
\SI{\val{s242-J-oh}}{\hertz} mit den $\mathrm{CH_2}$-Protonen jetzt die Rolle von $\Delta\nu$
spielt.
```
Reason: the noun as apposition to the symbol (P4 model reversed).

**F63** · Where: ch24_02.tex:386–389 · Severity: suggestion · Pattern: C
Now:
```tex
Spektren bei \SI{\val{s242-deet-mhz}}{\mega\hertz} zwischen
\SI{\val{s242-deet-tlo}}{\degreeCelsius} und \SI{\val{s242-deet-thi}}{\degreeCelsius}, ausgewertet
mit dem Zwei-Platz-Modell aus Abbildung~\ref{fig-ch24-shi-coal}, ergaben bei jeder Temperatur die
Geschwindigkeitskonstante des Austauschs.
```
Proposed:
```tex
Spektren bei \SI{\val{s242-deet-mhz}}{\mega\hertz} zwischen
\SI{\val{s242-deet-tlo}}{\degreeCelsius} und \SI{\val{s242-deet-thi}}{\degreeCelsius} wurden
mit dem Zwei-Platz-Modell aus Abbildung~\ref{fig-ch24-shi-coal} ausgewertet und ergaben bei jeder Temperatur die
Geschwindigkeitskonstante des Austauschs.
```
Reason: a participle insertion separates a long subject from its verb.

**F64** · Where: ch24_02.tex:389–391 · Severity: suggestion · Pattern: G
Now:
```tex
Die Anpassung dieser Geschwindigkeitskonstanten an die
Eyring-Gleichung in ihrer nach Enthalpie- und Entropiefaktor getrennten Form,
Gl.~\ref{eq-ch11-cls-eyringhs}, ergab
```
Proposed:
```tex
Passt man diese Geschwindigkeitskonstanten an die
Eyring-Gleichung in der Form mit getrenntem Enthalpie- und Entropiefaktor an
(Gl.~\ref{eq-ch11-cls-eyringhs}), so erhält man
```
Reason: nominal subject with a participle chain and an equation apposition before the verb; English has the impersonal passive here.

### ch24_02_practice.tex

**F65** · Where: ch24_02_practice.tex:12–13 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Wie weit oberhalb von TMS liegt jedes Signal an jedem der beiden
Spektrometer, in Hertz, und wie weit liegen die beiden Signale auseinander?
```
Proposed:
```tex
(a) Wie weit (in Hertz) liegt jedes Signal an jedem der beiden
Spektrometer oberhalb von TMS, und wie weit liegen die beiden Signale auseinander?
```
Reason: the unit trails after the question as an afterthought.

**F66** · Where: ch24_02_practice.tex:16–17 · Severity: suggestion · Pattern: B
Now:
```tex
von (a) Diethylether, $\mathrm{CH_3CH_2OCH_2CH_3}$, einem gängigen Extraktionsmittel, und (b)
2-Chlorpropan, $\mathrm{(CH_3)_2CHCl}$, aussehen.
```
Proposed:
```tex
von (a) Diethylether ($\mathrm{CH_3CH_2OCH_2CH_3}$), einem gängigen Extraktionsmittel, und (b)
2-Chlorpropan ($\mathrm{(CH_3)_2CHCl}$) aussehen.
```
Reason: two formula appositions and a name apposition in one indirect question.

**F67** · Where: ch24_02_practice.tex:43–45 · Severity: suggestion · Pattern: D
Now:
```tex
ist der Austausch des OH-Protons von
Ethanol langsam genug, dass seine Kopplung mit den $\mathrm{CH_2}$-Protonen,
$J=\SI{\val{s242-J-oh}}{\hertz}$, sichtbar wird,
```
Proposed:
```tex
ist der Austausch des OH-Protons von
Ethanol so langsam, dass die Kopplung des OH-Protons mit den $\mathrm{CH_2}$-Protonen
($J=\SI{\val{s242-J-oh}}{\hertz}$) sichtbar wird,
```
Reason: "langsam genug, dass" renders "slow enough for"; "seine" can point to the exchange.

**F68** · Where: ch24_02_practice.tex:55–57 · Severity: suggestion · Pattern: B
Now:
```tex
Wie weit müssten ihre
Linien auseinanderliegen, in Hertz und in ppm an einem Spektrometer mit
\SI{\val{s242-nu0}}{\mega\hertz}, damit
```
Proposed:
```tex
Wie weit müssten ihre
Linien an einem Spektrometer mit \SI{\val{s242-nu0}}{\mega\hertz} auseinanderliegen (in Hertz und in ppm),
damit
```
Reason: units and condition trail after the verb.

### ch24_02_solutions.tex

**F69** · Where: ch24_02_solutions.tex:4–5 · Severity: should-fix · Pattern: D
Now:
```tex
Entscheidend ist, wie lange das OH-Proton an einem Molekül bleibt,
verglichen mit $1/J$ für seine Kopplung mit den $\mathrm{CH_2}$-Protonen.
```
Proposed:
```tex
Entscheidend ist, wie lange das OH-Proton an einem Molekül bleibt,
gemessen an $1/J$ für seine Kopplung mit den $\mathrm{CH_2}$-Protonen.
```
Reason: the "verglichen mit" tail of OS's P3 sample.

**F70** · Where: ch24_02_solutions.tex:16–17 · Severity: suggestion · Pattern: B
Now:
```tex
also \SI{\val{s242-p-ea-sep-600}}{\kilo\hertz} auseinander, \val{s242-p-fratio}-mal so weit; drei
signifikante Stellen, wie die Verschiebungen sie haben.
```
Proposed:
```tex
also \SI{\val{s242-p-ea-sep-600}}{\kilo\hertz} auseinander und damit \val{s242-p-fratio}-mal so weit. Die Werte haben drei
signifikante Stellen, wie die Verschiebungen.
```
Reason: an apposition and then a verbless fragment after the semicolon.

**F71** · Where: ch24_02_solutions.tex:104–106 · Severity: suggestion · Pattern: A
Now:
```tex
Ethanol wird also zu $\mathrm{CH_3CH_2OD}$, und sein früheres
OH-Proton geht in das Lösungsmittel über, wo es zur HOD-Linie des Lösungsmittels beiträgt, statt ein
Ethanolsignal zu ergeben.
```
Proposed:
```tex
Ethanol wird also zu $\mathrm{CH_3CH_2OD}$. Sein früheres
OH-Proton geht in das Lösungsmittel über und trägt dort zur HOD-Linie bei, statt ein
Ethanolsignal zu ergeben.
```
Reason: a 50-word sentence with ", und" and "Lösungsmittel" three times.

**F72** · Where: ch24_02_solutions.tex:106–107 · Severity: suggestion · Pattern: E
Now:
```tex
Das Deuterium, das seinen Platz einnimmt, ergibt im Protonenspektrum keine
Linie, aus dem in \ref{prc-ch24-nuc-deuterium} gefundenen Grund.
```
Proposed:
```tex
Das Deuterium, das seinen Platz einnimmt, ergibt aus dem in \ref{prc-ch24-nuc-deuterium} gefundenen Grund im Protonenspektrum keine
Linie.
```
Reason: the known reason belongs before the new statement, not after it.

### ch24_03.tex

**F73** · Where: ch24_03.tex:12–14 · Severity: should-fix · Pattern: E
Now:
```tex
In einem Gerät mit \SI{\val{s243-B0-src}}{\tesla} erholen sich die Wasserprotonen der weißen Substanz
von einem Radiopuls mit einer Zeitkonstante von \SI{\val{s243-wm-T1}}{\milli\second}, die der grauen
Substanz der Großhirnrinde mit \SI{\val{s243-gm-T1}}{\milli\second}.
```
Proposed:
```tex
In einem Gerät mit \SI{\val{s243-B0-src}}{\tesla} beträgt die Zeitkonstante, mit der sich die Wasserprotonen
von einem Radiopuls erholen, in der weißen Substanz \SI{\val{s243-wm-T1}}{\milli\second} und in der grauen
Substanz der Großhirnrinde \SI{\val{s243-gm-T1}}{\milli\second}.
```
Reason: "von einem Radiopuls mit einer Zeitkonstante" reads as a pulse with a time constant; the elliptic second clause has no verb.

**F74** · Where: ch24_03.tex:17 · Severity: suggestion · Pattern: D
Now:
```tex
Um zu sehen, wie, verfolgen wir die Protonen durch ein Experiment.
```
Proposed:
```tex
Um zu verstehen, wie das gelingt, verfolgen wir die Protonen durch ein Experiment.
```
Reason: "Um zu sehen, wie," renders "To see how".

**F75** · Where: ch24_03.tex:30–31 · Severity: suggestion · Pattern: B
Now:
```tex
Im Gleichgewicht zeigt $\vect{M}$ entlang des Feldes, der
$z$-Achse, mit dem Betrag $M_0$, den der Besetzungsüberschuss festlegt.
```
Proposed:
```tex
Im Gleichgewicht zeigt $\vect{M}$ entlang des Feldes (der
$z$-Achse); ihren Betrag $M_0$ legt der Besetzungsüberschuss fest.
```
Reason: an apposition and a "mit" tail with a relative clause after the verb.

**F76** · Where: ch24_03.tex:37 · Severity: suggestion · Pattern: D
Now:
```tex
Weil sie über eine enorme Zahl von Kernen summiert,
```
Proposed:
```tex
Weil sie eine Summe über eine enorme Zahl von Kernen ist,
```
Reason: intransitive "summiert" renders "sums".

**F77** · Where: ch24_03.tex:40–43 · Severity: should-fix · Pattern: C
Now:
```tex
Für das Feld des Geräts, das mit den Gewebedaten als \SI{\val{s243-B0-src}}{\tesla} angegeben ist,
verwenden wir in unseren Rechnungen den Wert \SI{\val{s243-B0}}{\tesla}, und dort ist
$\nu_\mathrm{L}=\val{s241-gammap-2pi}\ \mathrm{MHz\,T^{-1}}\times\SI{\val{s243-B0}}{\tesla}$
${}=\SI{\val{s243-nuL}}{\mega\hertz}$, im Radiofrequenzbereich.
```
Proposed:
```tex
Mit den Gewebedaten ist das Feld des Geräts als \SI{\val{s243-B0-src}}{\tesla} angegeben;
in unseren Rechnungen verwenden wir dafür den Wert \SI{\val{s243-B0}}{\tesla}. Dort ist
$\nu_\mathrm{L}=\val{s241-gammap-2pi}\ \mathrm{MHz\,T^{-1}}\times\SI{\val{s243-B0}}{\tesla}$
${}=\SI{\val{s243-nuL}}{\mega\hertz}$; diese Frequenz liegt im Radiofrequenzbereich.
```
Reason: "das … angegeben ist" can point to "Feld" or "Geräts"; ", im Radiofrequenzbereich" trails.

**F78** · Where: ch24_03.tex:45–46 · Severity: should-fix · Pattern: C
Now:
```tex
Um $\vect{M}$ zu kippen, erzeugt eine Spule um die Probe ein schwaches Magnetfeld $\vect{B}_1$,
senkrecht zum statischen Feld $\vect{B}_0$, das sich mit der Larmor-Frequenz um die $z$-Achse dreht.
```
Proposed:
```tex
Um $\vect{M}$ zu kippen, erzeugt eine Spule um die Probe ein schwaches Magnetfeld $\vect{B}_1$
senkrecht zum statischen Feld $\vect{B}_0$. Das Feld $\vect{B}_1$ dreht sich mit der Larmor-Frequenz um die $z$-Achse.
```
Reason: "das sich … dreht" attaches to the nearest neuter noun, the static field, which does not turn.

**F79** · Where: ch24_03.tex:100 · Severity: suggestion · Pattern: E
Now:
```tex
eine Wechselspannung, so wie ein Magnet, der sich in einer Spule dreht, in einem Generator.
```
Proposed:
```tex
eine Wechselspannung; ebenso induziert in einem Generator ein Magnet, der sich in einer Spule dreht, eine Spannung.
```
Reason: the elliptic "so wie ein Magnet …, in einem Generator." has no verb; German does not leave it out.

**F80** · Where: ch24_03.tex:114–116 · Severity: suggestion · Pattern: B
Now:
```tex
Eine Probe mit mehreren Protonenarten, jede mit ihrer eigenen chemischen Verschiebung $\delta$
(Abschnitt~\ref{sec-ch24-shifts}), ergibt nach dem Superpositionsprinzip aus
Abschnitt~\ref{sec-ch13-waves} eine Summe solcher Terme, einen bei jeder Frequenz.
```
Proposed:
```tex
Enthält eine Probe mehrere Protonenarten, jede mit ihrer eigenen chemischen Verschiebung $\delta$
(Abschnitt~\ref{sec-ch24-shifts}), so ergibt sich nach dem Superpositionsprinzip aus
Abschnitt~\ref{sec-ch13-waves} eine Summe solcher Terme mit je einem Term bei jeder Frequenz.
```
Reason: an apposition between subject and verb and a verbless tail at the end.

**F81** · Where: ch24_03.tex:160–162 · Severity: suggestion · Pattern: B
Now:
```tex
ergibt sie zwei Linien
(Abbildung~\ref{fig-ch24-pul-fid}b), bei \SI{\val{s243-nu-fat}}{\hertz} und
\SI{\val{s243-nu-water}}{\hertz}, mit Flächen im Verhältnis der Fett- und Wasserprotonen.
```
Proposed:
```tex
ergibt sie zwei Linien bei \SI{\val{s243-nu-fat}}{\hertz} und
\SI{\val{s243-nu-water}}{\hertz} (Abbildung~\ref{fig-ch24-pul-fid}b); ihre Flächen stehen im Verhältnis der Fett- und Wasserprotonen.
```
Reason: reference, values and areas follow the object as three tails.

**F82** · Where: ch24_03.tex:172–174 · Severity: should-fix · Pattern: B
Now:
```tex
Ein echtes Spektrometer zeichnet daher auch einen zweiten Kanal
auf, gegen eine um ein Viertel der Periodendauer verschobene Referenz, in dem das Signal
$S_0\sin(2\pi\nu t)\,\mathrm{e}^{-t/T_2}$ lautet.
```
Proposed:
```tex
Ein echtes Spektrometer zeichnet daher auch einen zweiten Kanal gegen eine Referenz
auf, die um ein Viertel der Periodendauer verschoben ist. In diesem Kanal lautet das Signal
$S_0\sin(2\pi\nu t)\,\mathrm{e}^{-t/T_2}$.
```
Reason: after the particle "auf" come a participle phrase and a relative "in dem" far from "Kanal".

**F83** · Where: ch24_03.tex:176–178 · Severity: suggestion · Pattern: A
Now:
```tex
Die Transformation multipliziert das Signal außerdem mit
$\sin 2\pi\nu t$, was Komponenten erfasst, die phasenverschoben beginnen, und die beiden Ergebnisse
werden mit
```
Proposed:
```tex
Die Transformation multipliziert das Signal außerdem mit
$\sin 2\pi\nu t$; so erfasst sie Komponenten, die phasenverschoben beginnen. Die beiden Ergebnisse
werden mit
```
Reason: "was … erfasst, die …, und die beiden Ergebnisse werden" chains three clauses.

**F84** · Where: ch24_03.tex:200–201 · Severity: suggestion · Pattern: A
Now:
```tex
Bei $t=0$ liefert die Gleichung den Anfangswert, und für Zeiten,
die viel länger als $T_1$ sind,
```
Proposed:
```tex
Bei $t=0$ liefert die Gleichung den Anfangswert. Für Zeiten,
die viel länger als $T_1$ sind,
```
Reason: two ", und" in one sentence join three statements.

**F85** · Where: ch24_03.tex:204–205 · Severity: should-fix · Pattern: E
Now:
```tex
Die Komponente quer zum Feld klingt auf null ab, während die Momente ihre gemeinsame Phase verlieren,
durch die \term{transversale Relaxation}, auch Spin-Spin-Relaxation genannt:
```
Proposed:
```tex
Durch die \term{transversale Relaxation}, auch Spin-Spin-Relaxation genannt, klingt die Komponente quer zum Feld
auf null ab, während die Momente ihre gemeinsame Phase verlieren:
```
Reason: the defined term trails after the "während" clause, where "durch" first attaches to "verlieren".

**F86** · Where: ch24_03.tex:227–228 · Severity: suggestion · Pattern: B
Now:
```tex
Weil der Logarithmus die Exponentialfunktion
rückgängig macht, $\ln\mathrm{e}^{x}=x$, ist
```
Proposed:
```tex
Weil der Logarithmus die Exponentialfunktion
rückgängig macht ($\ln\mathrm{e}^{x}=x$), ist
```
Reason: §3c: a formula after the verb of the subordinate clause.

**F87** · Where: ch24_03.tex:238–240 · Severity: should-fix · Pattern: B
Now:
```tex
Die Gehirn-Rückenmarks-Flüssigkeit (Liquor) um das Gehirn,
nahezu freies Wasser, kommt dem nahe, mit $T_1=\SI{\val{s243-csf-T1}}{\milli\second}$ bei
\SI{\val{s243-B0-src}}{\tesla}.
```
Proposed:
```tex
Die Gehirn-Rückenmarks-Flüssigkeit (Liquor) um das Gehirn
ist nahezu freies Wasser und kommt diesem Wert mit $T_1=\SI{\val{s243-csf-T1}}{\milli\second}$ bei
\SI{\val{s243-B0-src}}{\tesla} nahe.
```
Reason: apposition before the verb, "dem" without a clear noun, and a "mit" tail after the particle.

**F88** · Where: ch24_03.tex:247 · Severity: suggestion · Pattern: D
Now:
```tex
und die Momente kommen wieder in Takt.
```
Proposed:
```tex
und die Momente laufen wieder im Takt.
```
Reason: "kommen wieder in Takt" renders "come back into step"; German says "im Takt laufen".

**F89** · Where: ch24_03.tex:299 · Severity: suggestion · Pattern: B
Now:
```tex
einer Richtung, $x$, gleichmäßig wächst.
```
Proposed:
```tex
einer Richtung $x$ gleichmäßig wächst.
```
Reason: the symbol names "Richtung" and needs no commas (§3c).

**F90** · Where: ch24_03.tex:312–314 · Severity: suggestion · Pattern: C
Now:
```tex
Gradienten entlang der
beiden anderen Richtungen, in wiederholten Experimenten mit verschiedenen Stärken angelegt, kodieren
die beiden anderen Koordinaten
```
Proposed:
```tex
Werden in wiederholten Experimenten Gradienten verschiedener Stärke entlang der
beiden anderen Richtungen angelegt, so kodieren diese Gradienten
die beiden anderen Koordinaten
```
Reason: a participle insertion between subject and verb.

**F91** · Where: ch24_03.tex:319–321 · Severity: should-fix · Pattern: B
Now:
```tex
so hinterlässt jeder Puls $M_z=0$, und der nächste findet
$M_z=M_0(1-\mathrm{e}^{-t/T_1})$ nachgewachsen vor, wobei $t$ jetzt der Abstand zwischen den Pulsen
ist.
```
Proposed:
```tex
so hinterlässt jeder Puls $M_z=0$. Bis zum nächsten Puls ist
$M_z=M_0(1-\mathrm{e}^{-t/T_1})$ nachgewachsen, wobei $t$ jetzt der Abstand zwischen den Pulsen
ist.
```
Reason: the separable verb "findet … vor" spans a formula and a participle (stil_de §3a).

**F92** · Where: ch24_03.tex:333–334 · Severity: suggestion · Pattern: F
Now:
```tex
indem es einen zeitlichen Ablauf wählt,
bei dem sich ihre Erholung unterscheidet.
```
Proposed:
```tex
indem es einen zeitlichen Ablauf wählt,
bei dem ihre Erholung verschieden verläuft.
```
Reason: "unterscheidet … unterscheidet" in one sentence.

**F93** · Where: ch24_03.tex:344–345 · Severity: suggestion · Pattern: D
Now:
```tex
wenn die Pulse weit genug auseinanderliegen,
dass sich jede Art vollständig erholt.
```
Proposed:
```tex
wenn die Pulse so weit auseinanderliegen,
dass sich jede Art vollständig erholt.
```
Reason: "weit genug …, dass" renders "far enough apart that".

**F94** · Where: ch24_03.tex:351 · Severity: suggestion · Pattern: E
Now:
```tex
die Protonen jedes Wassermoleküls, das in seine Nähe kommt.
```
Proposed:
```tex
die Protonen jedes Wassermoleküls, das in die Nähe des Ions kommt.
```
Reason: "seine" can point to the moment or the water molecule; the ion is two clauses back.

**F95** · Where: ch24_03.tex:353–355 · Severity: should-fix · Pattern: B
Now:
```tex
Das Ion addiert daher zu $1/T_1$ eine Rate, die gleich
seiner Konzentration mal seiner Relaxivität ist, der Rate, die es pro Konzentrationseinheit
hinzufügt.
```
Proposed:
```tex
Das Ion addiert daher zu $1/T_1$ eine Rate, die gleich
seiner Konzentration mal seiner Relaxivität ist. Die Relaxivität ist die Rate, die pro Konzentrationseinheit des Ions
hinzukommt.
```
Reason: ", der Rate, die" defines a new word in a trailing apposition after a relative clause.

**F96** · Where: ch24_03.tex:363–365 · Severity: should-fix · Pattern: C
Now:
```tex
Trifft es auf das Mittel in einer Konzentration von
\SI{\val{s243-gd-c}}{\milli\mole\per\litre} (eine gewählte Konzentration) und relaxiert das Mittel es
so wie im Blut, so steigt seine Rate
```
Proposed:
```tex
Trifft es auf das Mittel in einer Konzentration von
\SI{\val{s243-gd-c}}{\milli\mole\per\litre} (eine gewählte Konzentration) und relaxiert das Mittel die Wasserprotonen
so wie im Blut, so steigt die Rate des Wassers
```
Reason: in "relaxiert das Mittel es" either neuter can be subject; "seine Rate" can point to the agent.

**F97** · Where: ch24_03.tex:377–378 · Severity: suggestion · Pattern: B
Now:
```tex
${}=|g_\mathrm{e}|\mu_\mathrm{B}B$,
positiv, weil $g_\mathrm{e}$ negativ ist.
```
Proposed:
```tex
${}=|g_\mathrm{e}|\mu_\mathrm{B}B$;
er ist positiv, weil $g_\mathrm{e}$ negativ ist.
```
Reason: a verbless adjective tail after a formula chain.

**F98** · Where: ch24_03.tex:378–384 · Severity: should-fix · Pattern: D
Now:
```tex
Das Elektron absorbiert Strahlung der Frequenz $\nu$, die
durch
\begin{equation}
  h\nu=g\mu_\mathrm{B}B
  \label{eq-ch24-pul-epr}
\end{equation}
gegeben ist, wobei $g$ der \term[g-Wert]{$g$-Wert} ist.
```
Proposed:
```tex
Das Elektron absorbiert Strahlung, deren Frequenz $\nu$ die Bedingung
\begin{equation}
  h\nu=g\mu_\mathrm{B}B
  \label{eq-ch24-pul-epr}
\end{equation}
erfüllt; dabei ist $g$ der \term[g-Wert]{$g$-Wert}.
```
Reason: the calque "durch … gegeben ist" spans the display (stil_de §3a), and "die" can point to "Strahlung" or "Frequenz".

**F99** · Where: ch24_03.tex:386–387 · Severity: should-fix · Pattern: B
Now:
```tex
Die ESR gibt $g$ als positive Zahl an, $g=|g_\mathrm{e}|=\val{s243-g}$ für das freie Elektron, dessen
unteres Niveau $m_s=-\tfrac{1}{2}$ ist, der Zustand, dessen Moment entlang des Feldes zeigt.
```
Proposed:
```tex
Die ESR gibt $g$ als positive Zahl an; für das freie Elektron ist $g=|g_\mathrm{e}|=\val{s243-g}$. Sein
unteres Niveau ist der Zustand $m_s=-\tfrac{1}{2}$; in ihm zeigt das Moment entlang des Feldes.
```
Reason: formula apposition after the particle, then "dessen …, der Zustand, dessen …".

**F100** · Where: ch24_03.tex:394–395 · Severity: suggestion · Pattern: B
Now:
```tex
$g\mu_\mathrm{B}/(\hbar\gamma)=\val{s243-epr-ratio}$, dem Faktor, um den das Moment des Elektrons das
des Protons übertrifft (\ref{prc-ch24-nuc-magneton}).
```
Proposed:
```tex
$g\mu_\mathrm{B}/(\hbar\gamma)=\val{s243-epr-ratio}$; um diesen Faktor übertrifft das Moment des Elektrons das
des Protons (\ref{prc-ch24-nuc-magneton}).
```
Reason: dative apposition with a relative clause after a formula.

**F101** · Where: ch24_03.tex:398–399 · Severity: should-fix · Pattern: B
Now:
```tex
$B=h\nu/(g\mu_\mathrm{B})=\SI{\val{s243-BX}}{\milli\tesla}$, einem Feld, in dem Protonen nur bei
\SI{\val{s243-BX-H}}{\mega\hertz} resonieren.
```
Proposed:
```tex
$B=h\nu/(g\mu_\mathrm{B})=\SI{\val{s243-BX}}{\milli\tesla}$. In diesem Feld resonieren Protonen nur bei
\SI{\val{s243-BX-H}}{\mega\hertz}.
```
Reason: ", einem Feld, in dem" is a trailing apposition; the sentence already carries a fronted apposition.

**F102** · Where: ch24_03.tex:403–404 · Severity: should-fix · Pattern: E
Now:
```tex
Die ESR hebt sie aus einer Probe heraus, deren übrige Moleküle diamagnetisch sind; das macht
sie zu einem direkten Weg,
```
Proposed:
```tex
Die ESR hebt sie aus einer Probe heraus, deren übrige Moleküle diamagnetisch sind; damit ist
die ESR ein direkter Weg,
```
Reason: the first "sie" means the species, the second the ESR; "das macht sie" also renders "which makes it".

**F103** · Where: ch24_03.tex:411–413 · Severity: should-fix · Pattern: B
Now:
```tex
Mit $n$ äquivalenten Protonen
spaltet die Linie in $n+1$ Linien mit den Binomialintensitäten des Pascalschen Dreiecks auf, nach
derselben Abzählung wie in Abschnitt~\ref{sec-ch24-shifts}.
```
Proposed:
```tex
Mit $n$ äquivalenten Protonen
spaltet sich die Linie nach derselben Abzählung wie in Abschnitt~\ref{sec-ch24-shifts} in $n+1$ Linien
mit den Binomialintensitäten des Pascalschen Dreiecks auf.
```
Reason: the "nach" phrase trails after the particle, and intransitive "spaltet … auf" needs "sich".

**F104** · Where: ch24_03.tex:424–425 · Severity: suggestion · Pattern: E
Now:
```tex
Die erste Ableitung der Absorption, wie ESR-Spektrometer sie
  aufzeichnen, gegen das Feld,
```
Proposed:
```tex
Die erste Ableitung der Absorption (so zeichnen ESR-Spektrometer sie
  auf) gegen das Feld,
```
Reason: the "wie" clause separates "Ableitung" from "gegen das Feld"; the parentheses keep the axis label together.

**F105** · Where: ch24_03.tex:427–428 · Severity: suggestion · Pattern: B
Now:
```tex
die Markierungen geben die relative Intensität an, die Fläche
  unter jeder Absorptionslinie;
```
Proposed:
```tex
die Markierungen geben die relative Intensität an, also die Fläche
  unter jeder Absorptionslinie;
```
Reason: an apposition after the verb particle reads as a second object.

**F106** · Where: ch24_03.tex:438–439 · Severity: suggestion · Pattern: A
Now:
```tex
so verbreitern sie sich und ändern ihre Form, und das Spektrum zeigt also, wie frei sich dieser Teil
des Proteins bewegt.
```
Proposed:
```tex
so verbreitern sie sich und ändern ihre Form. Das Spektrum zeigt also, wie frei sich dieser Teil
des Proteins bewegt.
```
Reason: the conclusion of the paragraph is chained to its last condition with ", und … also".

### ch24_03_practice.tex

**F107** · Where: ch24_03_practice.tex:10–12 · Severity: suggestion · Pattern: B
Now:
```tex
Für die Protonen
des Wassers, mit
$\gamma={\val{s241-gammap-m}\times10^{\val{s241-gammap-e}}}\ \mathrm{rad\,s^{-1}\,T^{-1}}$: (a) Wie
```
Proposed:
```tex
Für die Protonen
des Wassers ist
$\gamma={\val{s241-gammap-m}\times10^{\val{s241-gammap-e}}}\ \mathrm{rad\,s^{-1}\,T^{-1}}$. (a) Wie
```
Reason: a verbless fragment with a "mit" tail before the questions.

**F108** · Where: ch24_03_practice.tex:15–18 · Severity: should-fix · Pattern: B
Now:
```tex
(a) Schätzen Sie die Halbwertsbreite der NMR-Linie in Hertz ab,
für die Protonen des Liquors mit $T_2=\SI{\val{s243-csf-T2}}{\milli\second}$ und für die der weißen
Substanz mit $T_2=\SI{\val{s243-wm-T2}}{\milli\second}$, beide bei \SI{\val{s243-B0-src}}{\tesla},
unter der Annahme, dass allein die transversale Relaxation die Breite bestimmt.
```
Proposed:
```tex
(a) Nehmen Sie an, dass allein die transversale Relaxation die Breite bestimmt, und schätzen Sie die Halbwertsbreite der NMR-Linie in Hertz ab:
für die Protonen des Liquors mit $T_2=\SI{\val{s243-csf-T2}}{\milli\second}$ und für die der weißen
Substanz mit $T_2=\SI{\val{s243-wm-T2}}{\milli\second}$, beide bei \SI{\val{s243-B0-src}}{\tesla}.
```
Reason: after the particle "ab" come two objects, an apposition and the assumption, all as tails.

**F109** · Where: ch24_03_practice.tex:37–38 · Severity: suggestion · Pattern: B
Now:
```tex
fällt das $T_1$ des Liquors,
\SI{\val{s243-csf-T1}}{\milli\second}, auf die Hälfte?
```
Proposed:
```tex
fällt das $T_1$ des Liquors von
\SI{\val{s243-csf-T1}}{\milli\second} auf die Hälfte?
```
Reason: comma apposition of a value, as in OS's $R_\mathrm{H}$ example.

**F110** · Where: ch24_03_practice.tex:59–60 · Severity: should-fix · Pattern: C
Now:
```tex
Nehmen Sie diese Zeit als die kürzeste
Aufzeichnung, die sie auflöst.
```
Proposed:
```tex
Nehmen Sie an, dass eine Aufzeichnung mindestens so lange
dauern muss, um die beiden Kosinusfunktionen aufzulösen.
```
Reason: in "die sie auflöst" either pronoun can be subject, and "sie" can point to the sum or the two functions.

### ch24_03_solutions.tex

**F111** · Where: ch24_03_solutions.tex:19–20 · Severity: suggestion · Pattern: B
Now:
```tex
Multiplizieren mit $180°/\pi$ ergibt \val{s243-p1-deg}°, weniger als
die Hälfte eines 90°-Pulses,
```
Proposed:
```tex
Multiplizieren mit $180°/\pi$ ergibt \val{s243-p1-deg}°. Das ist weniger als
die Hälfte eines 90°-Pulses,
```
Reason: comparative tail after the result, followed by a "weil" clause.

**F112** · Where: ch24_03_solutions.tex:53–55 · Severity: should-fix · Pattern: B
Now:
```tex
das Mittel muss also die eigene Rate des Liquors hinzufügen,
$1/(\SI{\val{s243-csf-T1}}{\milli\second})=\SI{\val{s243-p5-rcsf}}{\per\second}$ (vier signifikante
Stellen, wie das hinterlegte $T_1$ sie hat).
```
Proposed:
```tex
das Mittel muss also die eigene Rate
$1/(\SI{\val{s243-csf-T1}}{\milli\second})=\SI{\val{s243-p5-rcsf}}{\per\second}$ des Liquors hinzufügen (vier signifikante
Stellen, wie das hinterlegte $T_1$ sie hat).
```
Reason: OS's P4 case: the formula names "die eigene Rate" and stands after the verb.

**F113** · Where: ch24_03_solutions.tex:77–79 · Severity: suggestion · Pattern: B
Now:
```tex
hat $2I+1=\val{s243-p7-nN}$
Orientierungen, $m_I=-\tfrac{1}{2}$ und $+\tfrac{1}{2}$, nahezu gleich besetzt, und jede verschiebt
```
Proposed:
```tex
hat $2I+1=\val{s243-p7-nN}$
nahezu gleich besetzte Orientierungen ($m_I=-\tfrac{1}{2}$ und $+\tfrac{1}{2}$), und jede verschiebt
```
Reason: formula apposition and participle tail after the object.

**F114** · Where: ch24_03_solutions.tex:98–99 · Severity: suggestion · Pattern: E
Now:
```tex
das ist die Grenze aus (b), bis auf einen Faktor $\pi$,
von der Linienbreite her gesehen.
```
Proposed:
```tex
von der Linienbreite her gesehen ist das bis auf einen Faktor $\pi$
die Grenze aus (b).
```
Reason: two qualifications trail after the statement; the point of view belongs in front.

**F115** · Where: ch24_03_solutions.tex:116–117 · Severity: suggestion · Pattern: B
Now:
```tex
Das Ergebnis hat die Form von Gl.~\ref{eq-ch10-seq-tmax}, der
Zeit, zu der ein Zwischenprodukt sein Maximum erreicht.
```
Proposed:
```tex
Das Ergebnis hat die Form von Gl.~\ref{eq-ch10-seq-tmax} für die
Zeit, zu der ein Zwischenprodukt sein Maximum erreicht.
```
Reason: the apposition equates an equation with a time.

**F116** · Where: ch24_03_solutions.tex:125–127 · Severity: suggestion · Pattern: B
Now:
```tex
$\val{s243-c2-sg}$, ein Unterschied von \val{s243-c2-diff}. (c) Bei \SI{\val{s243-TR}}{\milli\second}
beträgt der Unterschied $\val{s243-t1w-wm}-\val{s243-t1w-gm}=\val{s243-c2-diff500}$, etwas weniger,
aber der kürzere
```
Proposed:
```tex
$\val{s243-c2-sg}$; der Unterschied beträgt \val{s243-c2-diff}. (c) Bei \SI{\val{s243-TR}}{\milli\second}
beträgt der Unterschied $\val{s243-t1w-wm}-\val{s243-t1w-gm}=\val{s243-c2-diff500}$. Das ist etwas weniger,
aber der kürzere
```
Reason: two value appositions after the verb in successive parts.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 0 | 4 | 4 |
| B trailing appositions, formulas or values misplaced (§3c) | 24 | 41 | 65 |
| C nested relatives, participle chains, ambiguous relative pronouns | 7 | 5 | 12 |
| D calques | 2 | 12 | 14 |
| E English information order, ambiguous personal pronouns | 6 | 12 | 18 |
| F same stem twice | 0 | 1 | 1 |
| G nominal style | 0 | 2 | 2 |
| **Total** | **39** | **77** | **116** |

Paragraphs: 162 units (blank-line prose blocks of the three sections and the opener, with captions, boxes and worked
examples as they fall into blocks; each practice item and solution counted once; counted by script). 36 contain at
least one should-fix: **22.2 %**. With suggestions, 88 units (54.3 %) carry a flag.

Check by script: all 116 **Now** strings occur exactly once in their file and start at the stated line; every
`\val`, `\SI`, `\ref`, `\label`, `\term`, `\isotope` and digit of **Now** is kept in **Proposed**. The one addition
is the symbol $\vect{B}_1$ named once more as the subject in F78 (a symbol, not a number).

Not flagged on purpose: the book's "wir"/"Sie" register; "wahrscheinlich" in 24.1 and 24.2 (the English says
"probably"); "Relaxationsrate" and bare "Rate" for relaxation (term base exception, OS 2026-11-24); short "das das" or
"die die" relatives that read normally; comma appositions that only name a substance ("Methanol,
$\mathrm{CH_3OH}$" in tables); and the many sentences I would merely phrase differently.

## Verdict

Chapter 24 is correct, terminologically clean German, and the physics reads clearly. To a German professor of
physical chemistry it still reads like a careful translation in about one paragraph in five, somewhat more often than
Chapter 10. As there, the dominant fault is English placement of appositions, formulas and values after the verb or
after the wrong noun (§3c, P4), more than half the flags; Chapter 24 adds a cluster of pronouns with two possible
referents (es/es in the resonance paragraph, "sie" in 24.2 and 24.3, "relaxiert das Mittel es"), which are the
should-fixes a reader trips on most. The stiffness clusters in the number-carrying prose of 24.1 and in 24.3 (MRT,
ESR); the derivations, the mathematics notes and most solutions read naturally.

## For OS

None. Every proposed rewrite was checked against `book/src/ch24_*.tex`; each keeps all statements, conditions,
signs and numbers. Small word choices a fixer may want to see: "zuvor" in F15 renders the English pluperfect ("had
sent"); F14 has "deren Ausschlag vergrößern" for "build up its motion"; F64 uses "man", where the English has an
impersonal passive (stil_de §3 allows it); F96 names "die Wasserprotonen" so that number shows subject and object.
The English source was read at its current state (English 2.1), not at the commit the translation was made from.
