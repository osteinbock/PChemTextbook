# Fluency flags, Chapter 27 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: CLAUDE.md, `translations/de/agents/checker_fluency_de.md` (0.2),
  `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md`, `translations/de/checks/ch10/fluency_sample_os.md`; format model
  `translations/de/checks/ch10/fluency_flags.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch27_opener.tex`,
  `ch27_01.tex`, `ch27_02.tex`, `ch27_01_practice.tex`, `ch27_02_practice.tex`, `ch27_01_solutions.tex`,
  `ch27_02_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are code blocks; line breaks inside them are the file's own line breaks, so each
  **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\label`, `\term` and all math are kept; no number is typed.
- Pronoun rule (0.2): no rewrite leaves a relative pronoun that can point to two nouns or be read as subject or
  object. Twelve flags (F3, F18, F20, F23, F37, F38, F43, F54, F65, F66, F76, F85) remove such a pronoun from the
  current text.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c, §3a); (C) nested relative clauses, participle chains, ambiguous relative pronouns; (D) calques;
  (E) English information order; (F) the same stem twice; (G) nominal style.

## Flags

### ch27_01.tex

**F1** · Where: ch27_01.tex:16–18 · Severity: suggestion · Pattern: B
Now:
```tex
Für das Hydroxylradikal und Methan, die Reaktion mit
dem kleinsten sterischen Faktor, ergibt die Zählung das \val{s271-rat-ohch4}-Fache des gemessenen
Werts.
```
Proposed:
```tex
Für die Reaktion des Hydroxylradikals mit
Methan, die den kleinsten sterischen Faktor hat, ergibt die Zählung das \val{s271-rat-ohch4}-Fache des gemessenen
Werts.
```
Reason: a singular apposition ("die Reaktion") after two nouns makes the reader recount the subject.

**F2** · Where: ch27_01.tex:22–24 · Severity: should-fix · Pattern: B
Now:
```tex
aus Abschnitt~\ref{sec-ch11-collisions} als Molekül, das mit den Reaktanten im Gleichgewicht steht,
ausgenommen seine eine Bewegung über den Pass, und sie behandelt das Überqueren des Passes als
eigenen Schritt.
```
Proposed:
```tex
aus Abschnitt~\ref{sec-ch11-collisions} bis auf die eine Bewegung über den Pass als Molekül, das mit
den Reaktanten im Gleichgewicht steht. Das Überqueren des Passes behandelt sie als eigenen Schritt.
```
Reason: "ausgenommen seine eine Bewegung" trails after the relative clause and copies "its one motion"; the
", und sie behandelt" chain follows.

**F3** · Where: ch27_01.tex:27–28 · Severity: should-fix · Pattern: B
Now:
```tex
Tabelle~\ref{tab-ch11-cls-steric} und leiten aus ihr dann die Eyring-Gleichung her,
Gl.~\ref{eq-ch11-cls-eyring}, die Abschnitt~\ref{sec-ch11-collisions} ohne Herleitung angegeben hat.
```
Proposed:
```tex
Tabelle~\ref{tab-ch11-cls-steric} und leiten aus ihr dann die Eyring-Gleichung
(Gl.~\ref{eq-ch11-cls-eyring}) her, die in Abschnitt~\ref{sec-ch11-collisions} ohne Herleitung angegeben wurde.
```
Reason: the equation number stands after the verb particle; "die Abschnitt … angegeben hat" lets "die" be read
as subject (article-less "Abschnitt").

**F4** · Where: ch27_01.tex:32–34 · Severity: suggestion · Pattern: E
Now:
```tex
Im Sattelpunkt der Potentialfläche aus Abbildung~\ref{fig-ch11-cls-surface} sitzt der aktivierte
Komplex dort, wo die Energie quer zur Reaktionskoordinate ein Minimum und entlang der
Reaktionskoordinate ein Maximum hat.
```
Proposed:
```tex
Der aktivierte Komplex sitzt im Sattelpunkt der Potentialfläche aus
Abbildung~\ref{fig-ch11-cls-surface}. Dort hat die Energie quer zur Reaktionskoordinate ein Minimum und entlang der
Reaktionskoordinate ein Maximum.
```
Reason: "Im Sattelpunkt … dort, wo" locates the complex twice in one sentence.

**F5** · Where: ch27_01.tex:45 · Severity: suggestion · Pattern: A
Now:
```tex
Ebenen abknickt, und eine ist eine symmetrische Valenzschwingung, bei der sich die beiden äußeren
```
Proposed:
```tex
Ebenen abknickt. Die dritte ist eine symmetrische Valenzschwingung, bei der sich die beiden äußeren
```
Reason: "und eine ist eine" after a relative clause; "Die dritte" matches the next sentence's "Die vierte".

**F6** · Where: ch27_01.tex:56–57 · Severity: suggestion · Pattern: D
Now:
```tex
Thermodynamik, und die Reaktionsgeschwindigkeit wird zur Zahl der Komplexe mal der Häufigkeit, mit
der jeder einzelne pro Zeiteinheit den Pass überquert.
```
Proposed:
```tex
Thermodynamik, und die Reaktionsgeschwindigkeit wird zum Produkt aus der Zahl der Komplexe und der Häufigkeit, mit
der jeder einzelne pro Zeiteinheit den Pass überquert.
```
Reason: "wird zur Zahl … mal der Häufigkeit" renders "times" in prose; German names the product.

**F7** · Where: ch27_01.tex:64 · Severity: suggestion · Pattern: D
Now:
```tex
Zustandssummen pro Volumeneinheit, $q/V$, und das Verhältnis ist daher eines von Teilchendichten,
```
Proposed:
```tex
Zustandssummen pro Volumeneinheit ($q/V$), und das Verhältnis ist daher ein Quotient von Teilchendichten,
```
Reason: "eines von Teilchendichten" is the English "one of number densities".

**F8** · Where: ch27_01.tex:89–92 · Severity: should-fix · Pattern: B
Now:
```tex
Niveaus der Schwingungen des Komplexes quer zum Pass. Gepunktete Linien führen beide tiefsten
    Niveaus nach rechts, wo ein senkrechter Doppelpfeil zwischen ihnen mit Delta Doppelkreuz E null
    beschriftet ist, der Energie des tiefsten Niveaus des Komplexes über dem tiefsten Niveau von
    A + B.
```
Proposed:
```tex
Niveaus der Schwingungen des Komplexes quer zum Pass. Gepunktete Linien verlängern beide tiefsten
    Niveaus nach rechts. Dort steht zwischen ihnen ein senkrechter, mit Delta Doppelkreuz E null
    beschrifteter Doppelpfeil für die Energie des tiefsten Niveaus des Komplexes über dem tiefsten Niveau von
    A + B.
```
Reason: long description; the dative apposition "der Energie …" after the verb has no clear anchor, and
"führen … nach rechts" does not say that the lines extend the levels.

**F9** · Where: ch27_01.tex:109–111 · Severity: should-fix · Pattern: C
Now:
```tex
beieinander, sind aber nicht gleich. Sie unterscheiden sich um die Nullpunktsenergien, und die an
gemessene Geschwindigkeitskonstanten angepassten Barrieren unterscheiden sich darüber hinaus, weil
die beiden Theorien verschiedene Potenzen von $T$ vor die Exponentialfunktion setzen.
```
Proposed:
```tex
beieinander, sind aber nicht gleich. Sie unterscheiden sich um die Nullpunktsenergien. Passt man
beide Barrieren an gemessene Geschwindigkeitskonstanten an, so unterscheiden sie sich darüber hinaus, weil
die beiden Theorien verschiedene Potenzen von $T$ vor die Exponentialfunktion setzen.
```
Reason: "die an gemessene Geschwindigkeitskonstanten angepassten Barrieren" stacks a participle chain after
", und"; the reader first reads "die an" as a relative clause.

**F10** · Where: ch27_01.tex:116–117 · Severity: should-fix · Pattern: G
Now:
```tex
(Abschnitt~\ref{sec-ch10-mechanisms}), der Bildung des Komplexes im Quasigleichgewicht und seines
Überquerens des Passes,
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch10-mechanisms}): Bildung des Komplexes im Quasigleichgewicht und Überqueren
des Passes,
```
Reason: a genitive apposition ending in "seines Überquerens des Passes" (two genitives); a colon list reads at once.

**F11** · Where: ch27_01.tex:126–127 · Severity: suggestion · Pattern: A
Now:
```tex
das in einer Mulde ruht, sondern eine Konfiguration auf dem Weg über die Passhöhe, und es zählen nur
die Komplexe auf der Passhöhe, die sich auf die Produkte zu bewegen.
```
Proposed:
```tex
das in einer Mulde ruht, sondern eine Konfiguration auf dem Weg über die Passhöhe. Zudem zählen nur
die Komplexe auf der Passhöhe, die sich auf die Produkte zu bewegen.
```
Reason: the text announces two differences; the second hides in an ", und es" clause.

**F12** · Where: ch27_01.tex:131–134 · Severity: should-fix · Pattern: B
Now:
```tex
dieser Strecke ist die Bewegung über den Pass eine freie Translation in einer Dimension, die eines
Teilchens mit einer effektiven Masse $m$. Ihre Zustandssumme ist die einer Translationsrichtung aus
Abschnitt~\ref{sec-ch25-transrot}, $(2\pi mk_\mathrm{B}T)^{1/2}\delta/h$, und das ist der Faktor,
den Gl.~\ref{eq-ch27-rat-Kdag} herausnimmt.
```
Proposed:
```tex
dieser Strecke ist die Bewegung über den Pass die freie, eindimensionale Translation eines
Teilchens mit einer effektiven Masse $m$. Ihre Zustandssumme $(2\pi mk_\mathrm{B}T)^{1/2}\delta/h$ ist die einer
Translationsrichtung (Abschnitt~\ref{sec-ch25-transrot}), und das ist der Faktor,
den Gl.~\ref{eq-ch27-rat-Kdag} herausnimmt.
```
Reason: ", die eines Teilchens" first reads as a relative pronoun; the formula names the partition function but
stands after the section reference (§3c).

**F13** · Where: ch27_01.tex:137–138 · Severity: suggestion · Pattern: A
Now:
```tex
der Strecke, wobei die rückwärts laufenden als null zählen, beträgt die Vorwärtsgeschwindigkeit
$[k_\mathrm{B}T/(2\pi m)]^{1/2}$, und jeder Komplex verlässt die Strecke daher vorwärts mit der
```
Proposed:
```tex
der Strecke, wobei die rückwärts laufenden als null zählen, beträgt die Vorwärtsgeschwindigkeit
$[k_\mathrm{B}T/(2\pi m)]^{1/2}$. Jeder Komplex verlässt die Strecke daher vorwärts mit der
```
Reason: a participle opener, a "wobei" clause and an ", und daher" clause in one 45-word sentence.

**F14** · Where: ch27_01.tex:162–164 · Severity: should-fix · Pattern: B
Now:
```tex
trägt daher zu jeder Reaktion denselben Faktor $k_\mathrm{B}T/h$ bei, der bei
\SI{\val{s271-T}}{\kelvin} den Wert $\val{s271-kTh-m}\times10^{\val{s271-kTh-e}}\ \mathrm{s^{-1}}$
hat, den Wert aus Abschnitt~\ref{sec-ch11-collisions}.
```
Proposed:
```tex
trägt daher zu jeder Reaktion denselben Faktor $k_\mathrm{B}T/h$ bei. Bei
\SI{\val{s271-T}}{\kelvin} hat dieser Faktor wie in Abschnitt~\ref{sec-ch11-collisions} den Wert
$\val{s271-kTh-m}\times10^{\val{s271-kTh-e}}\ \mathrm{s^{-1}}$.
```
Reason: trailing apposition "den Wert aus Abschnitt" repeats "Wert" after the verb; "bei, der bei" stumbles.

**F15** · Where: ch27_01.tex:169–170 · Severity: suggestion · Pattern: D
Now:
```tex
\textit{Manche Studierende lesen $k_\mathrm{B}T/h$ als Schwingungsfrequenz des aktivierten Komplexes,
sodass ein steiferer Komplex den Pass schneller überqueren würde.}
```
Proposed:
```tex
\textit{Manche Studierende lesen $k_\mathrm{B}T/h$ als Schwingungsfrequenz des aktivierten Komplexes;
demnach würde ein steiferer Komplex den Pass schneller überqueren.}
```
Reason: "sodass … würde" copies "so that … would"; German states the consequence of the reading.

**F16** · Where: ch27_01.tex:173–174 · Severity: suggestion · Pattern: B
Now:
```tex
zwischen der Zahl der Komplexe und der Häufigkeit ihres Überquerens weg. Was bleibt,
$k_\mathrm{B}T/h$, enthält nichts als die Temperatur und zwei Konstanten und ist bei gegebener
```
Proposed:
```tex
zwischen der Zahl der Komplexe und der Häufigkeit ihres Überquerens weg. Der verbleibende Faktor
$k_\mathrm{B}T/h$ enthält nichts als die Temperatur und zwei Konstanten und ist bei gegebener
```
Reason: a formula as apposition to the free relative "Was bleibt" reads as English "What remains, X, …".

**F17** · Where: ch27_01.tex:184–185 · Severity: suggestion · Pattern: D
Now:
```tex
Geschwindigkeitskonstante. Mit allen Annahmen ausgeführt, die Herleitung~\ref{der-ch27-rat-tst}
nennt, ergeben diese Schritte
```
Proposed:
```tex
Geschwindigkeitskonstante. Führt man diese Schritte mit allen Annahmen aus, die Herleitung~\ref{der-ch27-rat-tst}
nennt, so ergibt sich
```
Reason: "Mit allen Annahmen ausgeführt, die …" is the English participle "Carried out with every assumption"; the
relative clause hangs off a participle.

**F18** · Where: ch27_01.tex:193–194 · Severity: suggestion · Pattern: C
Now:
```tex
Der Faktor $\kappa$ ist der \term{Transmissionskoeffizient}, ein Korrekturfaktor zu der
Geschwindigkeit, die die Zählung auf der Passhöhe vorhersagt.
```
Proposed:
```tex
Der Faktor $\kappa$ ist der \term{Transmissionskoeffizient}, ein Korrekturfaktor zu der
von der Zählung auf der Passhöhe vorhergesagten Geschwindigkeit.
```
Reason: "die die Zählung … vorhersagt": both nouns feminine singular, so "die" can be read as subject.

**F19** · Where: ch27_01.tex:196–197 · Severity: suggestion · Pattern: A
Now:
```tex
reagieren, und ein Komplex, der die Passhöhe überquert und dann umkehrt, senkt ihn unter 1. Eine
Reaktion, die unterhalb des Maximums durch die Barriere hindurchsickert, hebt ihn über 1.
```
Proposed:
```tex
reagieren. Ein Komplex, der die Passhöhe überquert und dann umkehrt, senkt ihn unter 1. Eine
Reaktion, die unterhalb des Maximums durch die Barriere tunnelt, hebt ihn über 1.
```
Reason: the ", und ein Komplex" chain joins definition and consequence; "hindurchsickert" (literal "leaks") is odd
for a reaction, and the next sentence names the effect "Tunneleffekt" (see "For OS").

**F20** · Where: ch27_01.tex:261–262 · Severity: suggestion · Pattern: C
Now:
```tex
Schwingung bleibt ihm nicht, denn das Dehnen der Bindung des Paares ist die Bewegung über den Pass,
die $K^\ddagger$ auslässt.
```
Proposed:
```tex
Schwingung bleibt ihm nicht, denn das Dehnen der Bindung des Paares ist die Bewegung über den Pass,
die in $K^\ddagger$ fehlt.
```
Reason: "die $K^\ddagger$ auslässt" can be read as "the motion that leaves out K‡".

**F21** · Where: ch27_01.tex:284–285 · Severity: suggestion · Pattern: D
Now:
```tex
$(2\pi k_\mathrm{B}T)^{3/2}$, und die Massen fassen sich wegen
$\mu=m_\mathrm{A}m_\mathrm{B}/(m_\mathrm{A}+m_\mathrm{B})$ zu $1/\mu^{3/2}$ zusammen.
```
Proposed:
```tex
$(2\pi k_\mathrm{B}T)^{3/2}$, und die Massen lassen sich wegen
$\mu=m_\mathrm{A}m_\mathrm{B}/(m_\mathrm{A}+m_\mathrm{B})$ zu $1/\mu^{3/2}$ zusammenfassen.
```
Reason: reflexive "fassen sich zusammen" renders "combine"; German uses "lassen sich zusammenfassen".

**F22** · Where: ch27_01.tex:292–293 · Severity: suggestion · Pattern: D
Now:
```tex
$\pi(r^\ddagger)^2$ ist der Stoßquerschnitt $\sigma$, mit dem Abstand im Komplex in der Rolle des
Stoßdurchmessers des Paares, und $(8k_\mathrm{B}T/(\pi\mu))^{1/2}$ ist die mittlere
```
Proposed:
```tex
$\pi(r^\ddagger)^2$ ist der Stoßquerschnitt $\sigma$, wobei der Abstand im Komplex die Rolle des
Stoßdurchmessers des Paares spielt, und $(8k_\mathrm{B}T/(\pi\mu))^{1/2}$ ist die mittlere
```
Reason: "mit dem Abstand … in der Rolle des" is the English absolute construction "with X in the role of".

**F23** · Where: ch27_01.tex:295–296 · Severity: should-fix · Pattern: C
Now:
```tex
Nullpunktsenergien, also ist $\Delta^\ddagger E_0$ die Höhe des Maximums über den getrennten Atomen,
die Energie, die die Stoßtheorie $E_\mathrm{min}$ nennt.
```
Proposed:
```tex
Nullpunktsenergien, also ist $\Delta^\ddagger E_0$ die Höhe des Maximums über den getrennten Atomen;
in der Stoßtheorie heißt diese Energie $E_\mathrm{min}$.
```
Reason: trailing apposition plus "die die Stoßtheorie … nennt" with two feminine singulars: "die" reads as subject
or object.

**F24** · Where: ch27_01.tex:301–302 · Severity: suggestion · Pattern: D
Now:
```tex
einen Stoß vorzustellen. Hat ein Atom ein entartetes Grundniveau, so multiplizieren die
elektronischen Entartungsgrade von Komplex und Atomen das Ergebnis als ein weiteres Verhältnis.
```
Proposed:
```tex
einen Stoß vorzustellen. Hat ein Atom ein entartetes Grundniveau, so kommt das Verhältnis der
elektronischen Entartungsgrade von Komplex und Atomen als weiterer Faktor zum Ergebnis hinzu.
```
Reason: "multiplizieren das Ergebnis als ein weiteres Verhältnis" copies "multiply the result as one more ratio".

**F25** · Where: ch27_01.tex:304 · Severity: suggestion · Pattern: D
Now:
```tex
Die Potenzen der Temperatur erzählen dasselbe.
```
Proposed:
```tex
Die Potenzen der Temperatur zeigen dasselbe.
```
Reason: "erzählen dasselbe" is "tell the same story"; powers do not narrate in German.

**F26** · Where: ch27_01.tex:321–323 · Severity: suggestion · Pattern: A
Now:
```tex
\mathrm{kg}$ und $I^\ddagger=\val{s271-a-I-m}\times10^{\val{s271-a-I-e}}\ \mathrm{kg\,m^2}$, und der
Komplex hat $q_\mathrm{R}^\ddagger=\val{s271-a-qR}$ Rotationszustände, die bei
\SI{\val{s271-T}}{\kelvin} erreichbar sind.
```
Proposed:
```tex
\mathrm{kg}$ und $I^\ddagger=\val{s271-a-I-m}\times10^{\val{s271-a-I-e}}\ \mathrm{kg\,m^2}$. Bei
\SI{\val{s271-T}}{\kelvin} sind für den Komplex $q_\mathrm{R}^\ddagger=\val{s271-a-qR}$
Rotationszustände erreichbar.
```
Reason: three results joined by "also ist …, und der Komplex hat" in one sentence of four values.

**F27** · Where: ch27_01.tex:325–327 · Severity: suggestion · Pattern: D
Now:
```tex
Eine Rotationszustandssumme dieser Größe ist es,
die den Stoßquerschnitt festlegt, und Moleküle verlieren einen Teil solcher Summen, wenn sie sich
zusammenlagern.
```
Proposed:
```tex
Gerade eine Rotationszustandssumme dieser Größe
legt den Stoßquerschnitt fest, und Moleküle verlieren einen Teil solcher Summen, wenn sie sich
zusammenlagern.
```
Reason: the cleft "ist es, die" is an English construction; "Gerade" keeps the emphasis.

**F28** · Where: ch27_01.tex:338–339 · Severity: should-fix · Pattern: D
Now:
```tex
nur ihr tiefstes Niveau, $q_\mathrm{V}\approx1$. Jeder solche Tausch teilt $K^\ddagger$ daher,
verglichen mit der Zwei-Atom-Formel, ungefähr durch die Zahl der Rotationszustände einer Rotation.
```
Proposed:
```tex
nur ihr tiefstes Niveau, $q_\mathrm{V}\approx1$. Gegenüber der Zwei-Atom-Formel teilt jeder solche
Tausch $K^\ddagger$ daher ungefähr durch die Zahl der Rotationszustände einer Rotation.
```
Reason: the inserted "verglichen mit …" splits "teilt … durch"; the comparison belongs in front.

**F29** · Where: ch27_01.tex:354–357 · Severity: should-fix · Pattern: A
Now:
```tex
Zwei-Atom-Formel enthält bereits zwei Rotationen des Komplexes, also ist die Zahl der verlorenen
Rotationen gleich der Zahl der Rotationen der Reaktanten minus der Zahl der Rotationen des
Komplexes, die über diese zwei hinausgehen, wobei der Komplex zwei Rotationen behält, wenn er linear
ist, und drei, wenn nicht.
```
Proposed:
```tex
Zwei-Atom-Formel enthält bereits zwei Rotationen des Komplexes. Die Zahl der verlorenen
Rotationen ist also gleich der Zahl der Rotationen der Reaktanten minus der Zahl der Rotationen des
Komplexes, die über diese zwei hinausgehen. Dabei behält der Komplex zwei Rotationen, wenn er linear
ist, und drei, wenn nicht.
```
Reason: the counting rule, its relative clause and the "wobei" condition run to 50 words in one sentence.

**F30** · Where: ch27_01.tex:369–370 · Severity: suggestion · Pattern: B
Now:
```tex
wobei $q_\mathrm{V,neu}$ das Produkt der Zustandssummen der neuen Schwingungen ist, etwa 1 für
steife Schwingungen, und $q_\mathrm{R,verl}$ das Produkt der Faktoren $(T/\Theta_\mathrm{R})^{1/2}$
```
Proposed:
```tex
wobei $q_\mathrm{V,neu}$ das Produkt der Zustandssummen der neuen Schwingungen ist (etwa 1 für
steife Schwingungen) und $q_\mathrm{R,verl}$ das Produkt der Faktoren $(T/\Theta_\mathrm{R})^{1/2}$
```
Reason: the value after "ist," reads as a third item of the "wobei" list.

**F31** · Where: ch27_01.tex:379–380 · Severity: suggestion · Pattern: B
Now:
```tex
\val{s271-pd-CH4} und eine des Kohlenstoffdioxids, dessen schwere Sauerstoffatome weit von seinem
Schwerpunkt entfernt liegen, etwa \val{s271-pd-CO2}.
```
Proposed:
```tex
\val{s271-pd-CH4} und eine des Kohlenstoffdioxids etwa \val{s271-pd-CO2}; seine schweren
Sauerstoffatome liegen weit vom Schwerpunkt entfernt.
```
Reason: the value is pushed behind a relative clause, away from its noun (§3c), while the three values before stand
next to theirs.

**F32** · Where: ch27_01.tex:386 · Severity: suggestion · Pattern: B
Now:
```tex
$\val{s271-fh2-rr}-(\val{s271-fh2-rc}-2)=\val{s271-nl-fh2}$, beide Rotationen von $\mathrm{H_2}$. Mit
```
Proposed:
```tex
$\val{s271-fh2-rr}-(\val{s271-fh2-rc}-2)=\val{s271-nl-fh2}$: Beide Rotationen von $\mathrm{H_2}$ gehen verloren. Mit
```
Reason: a verbless apposition after a calculation.

**F33** · Where: ch27_01.tex:391–392 · Severity: should-fix · Pattern: A
Now:
```tex
von F und vom linearen Komplex sind gleich 1, es gibt also zwei Pässe, und
$P\approx\val{s271-nh-fh2}/\val{s271-ql-fh2}$ ${}=\val{s271-Pc-fh2}$, gegenüber dem gemessenen Wert
```
Proposed:
```tex
von F und vom linearen Komplex sind gleich 1; es gibt also zwei Pässe. Damit ist
$P\approx\val{s271-nh-fh2}/\val{s271-ql-fh2}$ ${}=\val{s271-Pc-fh2}$, gegenüber dem gemessenen Wert
```
Reason: four clauses joined by commas end in "und $P\approx$ …" without a verb.

**F34** · Where: ch27_01.tex:400–403 · Severity: should-fix · Pattern: G
Now:
```tex
Gesucht ist der sterische Faktor von $\mathrm{OH}+\mathrm{CH_4}\rightarrow\mathrm{H_2O}+\mathrm{CH_3}$
bei \SI{\val{s271-T}}{\kelvin}, abgeschätzt durch Zählen der verlorenen Rotationszustände und der
gewonnenen Schwingungszustände, und sein Vergleich mit dem gemessenen Wert aus
Tabelle~\ref{tab-ch11-cls-steric}.
```
Proposed:
```tex
Der sterische Faktor von $\mathrm{OH}+\mathrm{CH_4}\rightarrow\mathrm{H_2O}+\mathrm{CH_3}$
bei \SI{\val{s271-T}}{\kelvin} ist durch Zählen der verlorenen Rotationszustände und der
gewonnenen Schwingungszustände abzuschätzen und mit dem gemessenen Wert aus
Tabelle~\ref{tab-ch11-cls-steric} zu vergleichen.
```
Reason: "Gesucht ist X …, und sein Vergleich" makes the comparison a second sought object; the "zu"-infinitive
form is the one used for Ch. 10 (F20 there).

**F35** · Where: ch27_01.tex:409–410 · Severity: suggestion · Pattern: B
Now:
```tex
Schwingungen als steif behandeln und die äquivalenten Pässe aus den Symmetriezahlen zählen,
Gl.~\ref{eq-ch27-rat-steric}.
```
Proposed:
```tex
Schwingungen als steif behandeln und die äquivalenten Pässe aus den Symmetriezahlen zählen
(Gl.~\ref{eq-ch27-rat-steric}).
```
Reason: the equation reference trails after the verb as if it were a further step.

**F36** · Where: ch27_01.tex:415–417 · Severity: suggestion · Pattern: B
Now:
```tex
Schwingungen treten an ihre Stelle, zwei Deformationsschwingungen an der \mbox{C--H--O}-Verknüpfung,
die Deformationsschwingung des \mbox{H--O--H}-Winkels und eine Torsion um die \mbox{C--H--O}-Linie,
alle als steif angenommen, $q_\mathrm{V,neu}=1$.
```
Proposed:
```tex
Schwingungen treten an ihre Stelle: zwei Deformationsschwingungen an der \mbox{C--H--O}-Verknüpfung,
die Deformationsschwingung des \mbox{H--O--H}-Winkels und eine Torsion um die \mbox{C--H--O}-Linie.
Alle gelten als steif ($q_\mathrm{V,neu}=1$).
```
Reason: a list as trailing apposition, then a participle and a formula appended after it.

**F37** · Where: ch27_01.tex:428–429 · Severity: should-fix · Pattern: C
Now:
```tex
Wasserstoffatome des Methans kann angegriffen werden, und der Wasserstoff des OH kann dabei in
jeder von drei Lagen um die \mbox{C--H--O}-Linie stehen, die die steife Torsion auseinanderhält.
```
Proposed:
```tex
Wasserstoffatome des Methans kann angegriffen werden, und der Wasserstoff des OH kann dabei in
jeder von drei Lagen um die \mbox{C--H--O}-Linie stehen; die steife Torsion hält diese Lagen auseinander.
```
Reason: "die die steife Torsion auseinanderhält" can attach to "Linie" (as subject) or to "Lagen" (as object).

**F38** · Where: ch27_01.tex:439–440 · Severity: suggestion · Pattern: C
Now:
```tex
Zählung den elektronischen Faktor des OH aus, dessen zweifach entartetes Grundniveau eine zweite,
ebenfalls zweifach entartete Komponente \SI{\val{s271-oh-A}}{\per\centi\metre} darüber hat.
```
Proposed:
```tex
Zählung den elektronischen Faktor des OH aus. Das Grundniveau des OH ist zweifach entartet und hat
\SI{\val{s271-oh-A}}{\per\centi\metre} darüber eine zweite, ebenfalls zweifach entartete Komponente.
```
Reason: "dessen" can point to "Faktor" or to "OH"; the ground level belongs to OH.

**F39** · Where: ch27_01.tex:445–447 · Severity: suggestion · Pattern: B
Now:
```tex
\step{Jetzt Sie} Zählen Sie den sterischen Faktor von $\mathrm{F}+\mathrm{CH_4}$ ab, mit einem
nichtlinearen Komplex (er behält drei Rotationen), in dem F, H und C auf einer Linie liegen, und
vergleichen Sie ihn mit dem gemessenen Wert.
```
Proposed:
```tex
\step{Jetzt Sie} Nehmen Sie für $\mathrm{F}+\mathrm{CH_4}$ einen nichtlinearen Komplex an (er behält drei
Rotationen), in dem F, H und C auf einer Linie liegen. Zählen Sie den sterischen Faktor ab, und
vergleichen Sie ihn mit dem gemessenen Wert.
```
Reason: the condition trails after the separable verb "ab"; "ihn" then has three masculine candidates.

**F40** · Where: ch27_01.tex:497–499 · Severity: should-fix · Pattern: A
Now:
```tex
ist niedrig, $E_\mathrm{min}/R$ beträgt in Abschnitt~\ref{sec-ch11-collisions} nur
\SI{\val{s271-EoR-fch4}}{\kelvin}, sodass das Fluoratom auf der Passhöhe vermutlich noch weit vom
Wasserstoffatom entfernt ist, und die Deformationsschwingungen dort könnten so weich sein, dass
```
Proposed:
```tex
ist niedrig: $E_\mathrm{min}/R$ beträgt in Abschnitt~\ref{sec-ch11-collisions} nur
\SI{\val{s271-EoR-fch4}}{\kelvin}. Das Fluoratom ist auf der Passhöhe daher vermutlich noch weit vom
Wasserstoffatom entfernt, und die Deformationsschwingungen dort könnten so weich sein, dass
```
Reason: four clauses (comma splice, "sodass", ", und", "dass") in one 50-word sentence.

**F41** · Where: ch27_01.tex:508–510 · Severity: should-fix · Pattern: B
Now:
```tex
Bei einem Schritt erster Ordnung, einer unimolekularen Umlagerung oder einer Reaktion in Lösung,
behandelt wie in Abschnitt~\ref{sec-ch11-collisions}, bildet sich der Komplex aus einem einzigen
Reaktanten.\index{Eyring-Gleichung}
```
Proposed:
```tex
Bei einem Schritt erster Ordnung bildet sich der Komplex aus einem einzigen Reaktanten, so bei einer
unimolekularen Umlagerung oder bei einer Reaktion in Lösung, behandelt wie in
Abschnitt~\ref{sec-ch11-collisions}.\index{Eyring-Gleichung}
```
Reason: an apposition and a participle phrase stand between "Bei einem Schritt" and the verb.

**F42** · Where: ch27_01.tex:520 · Severity: suggestion · Pattern: B
Now:
```tex
womit die freie Aktivierungsenthalpie $\Delta^\ddagger G$ definiert ist, als molare freie Enthalpie
```
Proposed:
```tex
womit die freie Aktivierungsenthalpie $\Delta^\ddagger G$ definiert ist: als molare freie Enthalpie
```
Reason: the definition trails after the verb behind a comma; a colon marks it as the content of "definiert".

**F43** · Where: ch27_01.tex:526–527 · Severity: should-fix · Pattern: B
Now:
```tex
also Gl.~\ref{eq-ch11-cls-eyring}, die Gleichung, die Abschnitt~\ref{sec-ch11-collisions} ohne
Herleitung angegeben hat. Die Herleitung zeigt zweierlei, was die bloße Angabe nicht zeigte.
```
Proposed:
```tex
also Gl.~\ref{eq-ch11-cls-eyring}, die in Abschnitt~\ref{sec-ch11-collisions} ohne
Herleitung angegeben wurde. Die Herleitung zeigt zweierlei, was aus der bloßen Angabe nicht hervorging.
```
Reason: the apposition "die Gleichung, die …" repeats the noun, and "die Abschnitt … angegeben hat" can be read with
"die" as subject; "zeigt … zeigte" repeats the verb.

**F44** · Where: ch27_01.tex:541–543 · Severity: should-fix · Pattern: C
Now:
```tex
Im Jahr \val{s271-hist-year} veröffentlichte H. Eyring eine Arbeit, die die Geschwindigkeit einer
Reaktion als Produkt aus der Wahrscheinlichkeit des aktivierten Zustands, berechnet mit der
statistischen Thermodynamik, und der Geschwindigkeit formulierte, mit der dieser Zustand zerfällt.
```
Proposed:
```tex
Im Jahr \val{s271-hist-year} veröffentlichte H. Eyring eine Arbeit, in der er die Geschwindigkeit einer
Reaktion als Produkt aus der Wahrscheinlichkeit des aktivierten Zustands und der Geschwindigkeit
seines Zerfalls formulierte; die Wahrscheinlichkeit berechnete er mit der statistischen Thermodynamik.
```
Reason: "die die", a participle insertion inside the "aus … und" pair, the verb after 22 words and a second
relative clause after it.

### ch27_02.tex

**F45** · Where: ch27_02.tex:6 · Severity: suggestion · Pattern: A
Now:
```tex
gewonnen werden oder verloren gehen, und Nullpunktsenergien können Bindungen zu Wasserstoff um ein
```
Proposed:
```tex
gewonnen werden oder verloren gehen. Nullpunktsenergien können Bindungen zu Wasserstoff um ein
```
Reason: two unrelated statements of the key idea joined by ", und".

**F46** · Where: ch27_02.tex:8–9 · Severity: suggestion · Pattern: B
Now:
```tex
Tetrabenazin, ein Arzneistoff, der die unwillkürlichen Bewegungen bei der Huntington-Krankheit
dämpft, hat einen Zwilling, in dem einige seiner Wasserstoffatome durch Deuterium ersetzt sind.
```
Proposed:
```tex
Der Arzneistoff Tetrabenazin dämpft die unwillkürlichen Bewegungen bei der Huntington-Krankheit.
Er hat einen Zwilling, in dem einige seiner Wasserstoffatome durch Deuterium ersetzt sind.
```
Reason: an apposition with a relative clause holds the verb back by 13 words in the section's first sentence.

**F47** · Where: ch27_02.tex:10–14 · Severity: suggestion · Pattern: E
Now:
```tex
Ihre aktiven
Abbauprodukte bleiben mit einer Halbwertszeit von etwa \val{s272-drug-d-lo} bis
\val{s272-drug-d-hi} Stunden im Körper, gegenüber etwa \val{s272-drug-h-lo} und
\val{s272-drug-h-hi} Stunden bei denen des gewöhnlichen Arzneistoffs, wie die beiden
Fachinformationen aus getrennten Studien berichten.
```
Proposed:
```tex
Ihre aktiven
Abbauprodukte haben im Körper eine Halbwertszeit von etwa \val{s272-drug-d-lo} bis
\val{s272-drug-d-hi} Stunden, die des gewöhnlichen Arzneistoffs etwa \val{s272-drug-h-lo} und
\val{s272-drug-h-hi} Stunden; so berichten es die beiden
Fachinformationen aus getrennten Studien.
```
Reason: "gegenüber … bei denen des", then the source in a trailing "wie"-clause: three layers in English order.

**F48** · Where: ch27_02.tex:21–23 · Severity: suggestion · Pattern: B
Now:
```tex
Zustandssummen geben zuerst der Aktivierungsentropie eine Bedeutung, als Produkt aus $R$ und dem
Logarithmus eines Verhältnisses von Zustandszahlen; sie ist meist negativ, wenn sich zwei Moleküle
zu einem aktivierten Komplex vereinigen.
```
Proposed:
```tex
Zustandssummen geben zuerst der Aktivierungsentropie eine Bedeutung: Sie ist das Produkt aus $R$ und dem
Logarithmus eines Verhältnisses von Zustandszahlen und meist negativ, wenn sich zwei Moleküle
zu einem aktivierten Komplex vereinigen.
```
Reason: the "als"-phrase trails after the clause and leaves "sie" between "Bedeutung" and "Aktivierungsentropie".

**F49** · Where: ch27_02.tex:35–38 · Severity: should-fix · Pattern: B
Now:
```tex
was die Aktivierungsentropie zählt, wiederholen wir das
Ergebnis aus Abschnitt~\ref{sec-ch27-rates}, $k=\kappa(k_\mathrm{B}T/h)K^\ddagger$, wobei $\kappa$
der Transmissionskoeffizient und $K^\ddagger$ die Gleichgewichtskonstante des Komplexes mit seinen
Reaktanten ist, ohne den Faktor für die Bewegung entlang der Reaktionskoordinate.
```
Proposed:
```tex
was die Aktivierungsentropie zählt, wiederholen wir das
Ergebnis $k=\kappa(k_\mathrm{B}T/h)K^\ddagger$ aus Abschnitt~\ref{sec-ch27-rates}. Darin ist $\kappa$
der Transmissionskoeffizient und $K^\ddagger$ die Gleichgewichtskonstante des Komplexes mit seinen
Reaktanten, ohne den Faktor für die Bewegung entlang der Reaktionskoordinate.
```
Reason: the formula names "das Ergebnis" but follows the section reference (§3c), and "ohne den Faktor" trails
after the verb of the "wobei" clause.

**F50** · Where: ch27_02.tex:39–41 · Severity: suggestion · Pattern: C
Now:
```tex
bimolekulare Reaktion in der Gasphase erhält man $K^\ddagger$, indem man die jeweils pro
Volumeneinheit genommene Zustandssumme des Komplexes durch das Produkt der entsprechenden
Zustandssummen der beiden Reaktanten teilt und mit dem Boltzmann-Faktor
```
Proposed:
```tex
bimolekulare Reaktion in der Gasphase erhält man $K^\ddagger$, indem man die Zustandssumme des
Komplexes durch das Produkt der Zustandssummen der beiden Reaktanten teilt, jede pro Volumeneinheit
genommen, und mit dem Boltzmann-Faktor
```
Reason: "die jeweils pro Volumeneinheit genommene Zustandssumme" is a participle chain before the noun.

**F51** · Where: ch27_02.tex:60–61 · Severity: should-fix · Pattern: B
Now:
```tex
in $\mathrm{L\,mol^{-1}\,s^{-1}}$, wenn $c^\circ=\SI{\val{s272-cstd}}{\mole\per\litre}$ ist, die
Standardkonzentration aus Abschnitt~\ref{sec-ch10-sequence}.
```
Proposed:
```tex
in $\mathrm{L\,mol^{-1}\,s^{-1}}$, wenn $c^\circ$ die Standardkonzentration
\SI{\val{s272-cstd}}{\mole\per\litre} aus Abschnitt~\ref{sec-ch10-sequence} ist.
```
Reason: an apposition after "ist," at the end of the "wenn" clause.

**F52** · Where: ch27_02.tex:67 · Severity: suggestion · Pattern: F
Now:
```tex
ein, während das Verhältnis der Zustandssummen, ein Verhältnis der Zahlen zugänglicher Zustände, in
```
Proposed:
```tex
ein, während das Verhältnis der Zustandssummen, also der Zahlen zugänglicher Zustände, in
```
Reason: "Verhältnis … ein Verhältnis" in one clause.

**F53** · Where: ch27_02.tex:78–81 · Severity: should-fix · Pattern: B
Now:
```tex
Die Klammer ist die Zahl der Zustände des Komplexes, geteilt durch die Zahl der Zustände eines
Paares von Reaktanten, beide gezählt in dem Volumen, das einem Molekül bei der Standardkonzentration
zukommt, $1/(N_\mathrm{A}c^\circ)$, also \SI{\val{s272-v0}}{\nano\metre\cubed} bei
\SI{\val{s272-cstd}}{\mole\per\litre}.
```
Proposed:
```tex
Die Klammer ist die Zahl der Zustände des Komplexes, geteilt durch die Zahl der Zustände eines
Paares von Reaktanten. Beide sind in dem Volumen $1/(N_\mathrm{A}c^\circ)$ gezählt, das einem Molekül bei der
Standardkonzentration zukommt; bei \SI{\val{s272-cstd}}{\mole\per\litre} sind das
\SI{\val{s272-v0}}{\nano\metre\cubed}.
```
Reason: the formula names "das Volumen" but stands after the verb of the relative clause (§3c), followed by a
second value.

**F54** · Where: ch27_02.tex:103–104 · Severity: should-fix · Pattern: C
Now:
```tex
Die Temperaturabhängigkeit von Gl.~\ref{eq-ch27-act-bimol} ergibt die Aktivierungsenergie, die ein
Arrhenius-Diagramm misst, $E_\mathrm{a}=RT^2\,\mathrm{d}\ln k/\mathrm{d}T$ (Gl.~\ref{eq-ch10-arr-ea}).
```
Proposed:
```tex
Die Temperaturabhängigkeit von Gl.~\ref{eq-ch27-act-bimol} ergibt die Aktivierungsenergie, die man mit einem
Arrhenius-Diagramm misst: $E_\mathrm{a}=RT^2\,\mathrm{d}\ln k/\mathrm{d}T$ (Gl.~\ref{eq-ch10-arr-ea}).
```
Reason: "die ein Arrhenius-Diagramm misst" can be read with "die" as subject; the formula then trails after the
relative clause.

**F55** · Where: ch27_02.tex:112–114 · Severity: should-fix · Pattern: B
Now:
```tex
Der Logarithmus eines Produkts ist die Summe der Logarithmen, und ein konstanter Term, etwa
$\ln\kappa$ für ein $\kappa$, das sich mit der Temperatur nicht ändert, $\ln(k_\mathrm{B}/h)$ oder
$\ln c^\circ$, hat die Ableitung null.
```
Proposed:
```tex
Der Logarithmus eines Produkts ist die Summe der Logarithmen. Ein konstanter Term hat die Ableitung
null, etwa $\ln\kappa$ für ein $\kappa$, das sich mit der Temperatur nicht ändert, $\ln(k_\mathrm{B}/h)$ oder
$\ln c^\circ$.
```
Reason: three examples with a relative clause between subject and verb; the verb arrives after 20 words.

**F56** · Where: ch27_02.tex:116–118 · Severity: suggestion · Pattern: E
Now:
```tex
Eine konstante Energie, geteilt durch $-RT$, braucht
$\mathrm{d}(1/T)/\mathrm{d}T=-1/T^2$; sie trägt diese Energie, geteilt durch $RT^2$, bei, nach der
Multiplikation also die Energie selbst.
```
Proposed:
```tex
Für eine konstante Energie, geteilt durch $-RT$, braucht man
$\mathrm{d}(1/T)/\mathrm{d}T=-1/T^2$; ein solcher Term liefert diese Energie, geteilt durch $RT^2$,
nach der Multiplikation also die Energie selbst.
```
Reason: "Eine Energie … braucht" (a quantity needing a rule) and "bei, nach der" after the separable verb.

**F57** · Where: ch27_02.tex:121–123 · Severity: should-fix · Pattern: B
Now:
```tex
Der letzte Term, $-\Delta^\ddagger G^\circ/(RT)$, ist der Logarithmus einer Gleichgewichtskonstante,
die mit einem auf die Konzentration bezogenen Standardzustand geschrieben ist, $N_\mathrm{A}c^\circ
K^\ddagger$.
```
Proposed:
```tex
Der letzte Term, $-\Delta^\ddagger G^\circ/(RT)$, ist der Logarithmus der Gleichgewichtskonstante
$N_\mathrm{A}c^\circ K^\ddagger$, die mit einem auf die Konzentration bezogenen Standardzustand geschrieben ist.
```
Reason: the formula names the equilibrium constant but stands after the verb of the relative clause (§3c).

**F58** · Where: ch27_02.tex:126–128 · Severity: suggestion · Pattern: A
Now:
```tex
Der Term ändert sich daher so, wie es $-\Delta^\ddagger U/(RT)$ täte, wobei $\Delta^\ddagger U$ die
innere Energie des Komplexes über der der Reaktanten ist, und die Regel für $1/T$ aus dem
Mathe-Hinweis macht daraus $\Delta^\ddagger U$.
```
Proposed:
```tex
Der Term ändert sich daher so, wie es $-\Delta^\ddagger U/(RT)$ täte; dabei ist $\Delta^\ddagger U$ die
innere Energie des Komplexes über der der Reaktanten. Die Regel für $1/T$ aus dem
Mathe-Hinweis macht daraus $\Delta^\ddagger U$.
```
Reason: comparison, definition and the next step in one "wobei …, und" chain.

**F59** · Where: ch27_02.tex:130–132 · Severity: should-fix · Pattern: B
Now:
```tex
ideale Gase hängen $\Delta^\ddagger U$ und die Aktivierungsenthalpie über Gl.~\ref{eq-ch03-trn-hu}
zusammen, $\Delta^\ddagger H=\Delta^\ddagger U+\Delta\nu_\mathrm{g}RT$, dieselbe Buchführung wie in
Gl.~\ref{eq-ch10-arr-diff}.
```
Proposed:
```tex
ideale Gase hängen $\Delta^\ddagger U$ und die Aktivierungsenthalpie über Gl.~\ref{eq-ch03-trn-hu}
zusammen: $\Delta^\ddagger H=\Delta^\ddagger U+\Delta\nu_\mathrm{g}RT$, mit derselben Buchführung wie in
Gl.~\ref{eq-ch10-arr-diff}.
```
Reason: formula and a second apposition trail after the separable verb "zusammen".

**F60** · Where: ch27_02.tex:144–145 · Severity: suggestion · Pattern: C
Now:
```tex
den Druck bezogener Standardzustand, mit der Konzentration $p^\circ/(RT)$ des idealen Gases anstelle
von $c^\circ$, ergibt dasselbe $k$ und wieder $E_\mathrm{a}=\Delta^\ddagger H+2RT$; nur
```
Proposed:
```tex
den Druck bezogener Standardzustand ergibt mit der Konzentration $p^\circ/(RT)$ des idealen Gases anstelle
von $c^\circ$ dasselbe $k$ und wieder $E_\mathrm{a}=\Delta^\ddagger H+2RT$; nur
```
Reason: the "mit …"-insertion between subject and verb holds the verb back.

**F61** · Where: ch27_02.tex:148–149 · Severity: suggestion · Pattern: B
Now:
```tex
\val{s272-ea-pct}\,\% der Aktivierungsenergie von $\mathrm{OH}+\mathrm{CH_4}$,
\SI{\val{s272-ea-oh}}{\kilo\joule\per\mole} (Abschnitt~\ref{sec-ch11-collisions}).
```
Proposed:
```tex
\val{s272-ea-pct}\,\% der Aktivierungsenergie von $\mathrm{OH}+\mathrm{CH_4}$
(\SI{\val{s272-ea-oh}}{\kilo\joule\per\mole}, Abschnitt~\ref{sec-ch11-collisions}).
```
Reason: formula and value stand side by side with only a comma (§3a).

**F62** · Where: ch27_02.tex:165–170 · Severity: suggestion · Pattern: E
Now:
```tex
Der gemessene (empfohlene)
präexponentielle Faktor von $\mathrm{OH}+\mathrm{CH_4}$,
$\val{s272-q-A-m}\times10^{\val{s272-q-A-e}}\ \kcm$, wird nach Multiplikation mit
$N_\mathrm{A}=\val{s272-NA-m}\times10^{\val{s272-NA-e}}\ \mathrm{mol^{-1}}$ und Division durch
$\val{s272-cm3L}\ \mathrm{cm^3\,L^{-1}}$ (Abschnitt~\ref{sec-ch10-rates}) zu
$A=\val{s272-q-AL-m}\times10^{\val{s272-q-AL-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$.
```
Proposed:
```tex
Der gemessene (empfohlene)
präexponentielle Faktor von $\mathrm{OH}+\mathrm{CH_4}$ beträgt
$\val{s272-q-A-m}\times10^{\val{s272-q-A-e}}\ \kcm$. Multipliziert mit
$N_\mathrm{A}=\val{s272-NA-m}\times10^{\val{s272-NA-e}}\ \mathrm{mol^{-1}}$ und geteilt durch
$\val{s272-cm3L}\ \mathrm{cm^3\,L^{-1}}$ (Abschnitt~\ref{sec-ch10-rates}), ergibt er
$A=\val{s272-q-AL-m}\times10^{\val{s272-q-AL-e}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$.
```
Reason: the bracket "wird … zu" spans three values and a reference.

**F63** · Where: ch27_02.tex:188–192 · Severity: should-fix · Pattern: B
Now:
```tex
Standardkonzentration, \SI{\val{s272-v0}}{\nano\metre\cubed}, hat diese Bewegung etwa so viele
Zustände, wie dieses Volumen geteilt durch $\Lambda^3$ angibt, wobei
$\Lambda=\SI{\val{s272-q-lam}}{\pico\metre}$ die thermische Wellenlänge aus
Abschnitt~\ref{sec-ch25-transrot} für die reduzierte Masse des Paares,
\SI{\val{s272-q-mu}}{\gram\per\mole}, ist.
```
Proposed:
```tex
Standardkonzentration, \SI{\val{s272-v0}}{\nano\metre\cubed}, hat diese Bewegung etwa so viele
Zustände, wie dieses Volumen geteilt durch $\Lambda^3$ angibt. Dabei ist
$\Lambda=\SI{\val{s272-q-lam}}{\pico\metre}$ die thermische Wellenlänge aus
Abschnitt~\ref{sec-ch25-transrot} für die reduzierte Masse \SI{\val{s272-q-mu}}{\gram\per\mole}
des Paares.
```
Reason: the "wobei" clause ends in ", Wert, ist." with the verb stranded after an apposition.

**F64** · Where: ch27_02.tex:195–197 · Severity: should-fix · Pattern: C
Now:
```tex
dem gemessenen $A$ mit $\kappa=1$ folgt. Vollständig gezählt, mit den Termen der Größenordnung $R$,
die die Klammer auslässt, so wie die Sackur-Tetrode-Gleichung aus Abschnitt~\ref{sec-ch26-entropy}
eine Translation zählt, verliert allein die relative Translation
```
Proposed:
```tex
dem gemessenen $A$ mit $\kappa=1$ folgt. Die Klammer lässt Terme der Größenordnung $R$ aus. Zählt man
sie mit, so wie die Sackur-Tetrode-Gleichung aus Abschnitt~\ref{sec-ch26-entropy}
eine Translation zählt, so verliert allein die relative Translation
```
Reason: participle, "mit"-phrase, "die die" relative and a "so wie" clause stand before the verb (30 words).

**F65** · Where: ch27_02.tex:217–219 · Severity: should-fix · Pattern: C
Now:
```tex
(Abschnitt~\ref{sec-ch15-oscillator}). Im Komplex ist dieselbe Valenzschwingung zur Bewegung über
den Pass geworden, die keine Schwingung ist und keine Nullpunktsenergie hat
(Abschnitt~\ref{sec-ch27-rates}).
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch15-oscillator}). Im Komplex ist dieselbe Valenzschwingung zur Bewegung über
den Pass geworden. Diese Bewegung ist keine Schwingung und hat keine Nullpunktsenergie
(Abschnitt~\ref{sec-ch27-rates}).
```
Reason: "die keine Schwingung ist" can point to "Valenzschwingung" or to "Bewegung" (both feminine).

**F66** · Where: ch27_02.tex:230–232 · Severity: should-fix · Pattern: C
Now:
```tex
wobei $k_\mathrm{H}$ und $k_\mathrm{D}$ die Geschwindigkeitskonstanten für das leichte und das schwere
Isotop sind, deren Verhältnis Abschnitt~\ref{sec-ch15-tunneling} den kinetischen Isotopeneffekt
genannt hat.\index{kinetischer Isotopeneffekt}
```
Proposed:
```tex
wobei $k_\mathrm{H}$ und $k_\mathrm{D}$ die Geschwindigkeitskonstanten für das leichte und das schwere
Isotop sind. Ihr Verhältnis wurde in Abschnitt~\ref{sec-ch15-tunneling} kinetischer Isotopeneffekt
genannt.\index{kinetischer Isotopeneffekt}
```
Reason: double accusative with an article-less "Abschnitt": subject and object of "genannt hat" are not marked.

**F67** · Where: ch27_02.tex:238–240 · Severity: should-fix · Pattern: B
Now:
```tex
Die beiden Barrieren bleiben nur über ihre Differenz erhalten,
$\Delta^\ddagger E_0(\mathrm{D})-\Delta^\ddagger E_0(\mathrm{H})$, die in diesem Modell gleich der
Nullpunktsenergie der \mbox{C--H}-Valenzschwingung minus der der \mbox{C--D}-Valenzschwingung ist.
```
Proposed:
```tex
Die beiden Barrieren bleiben nur über ihre Differenz
$\Delta^\ddagger E_0(\mathrm{D})-\Delta^\ddagger E_0(\mathrm{H})$ erhalten. In diesem Modell ist sie gleich der
Nullpunktsenergie der \mbox{C--H}-Valenzschwingung minus der der \mbox{C--D}-Valenzschwingung.
```
Reason: the formula names "Differenz" but follows the verb (§3c), and a relative clause hangs on the formula.

**F68** · Where: ch27_02.tex:249–250 · Severity: suggestion · Pattern: B
Now:
```tex
  in der Mulde der Reaktanten, eingezeichnet in ihren berechneten Höhen über dem Boden,
  \val{s272-zpe-h} und \SI{\val{s272-zpe-d}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
  in der Mulde der Reaktanten, eingezeichnet in ihren berechneten Höhen
  \val{s272-zpe-h} und \SI{\val{s272-zpe-d}}{\kilo\joule\per\mole} über dem Boden.
```
Reason: the values name the heights but stand after "Boden" (§3c).

**F69** · Where: ch27_02.tex:257–261 · Severity: should-fix · Pattern: C
Now:
```tex
Ein Isotopeneffekt, der auftritt, wenn die Bindung zum Isotop in der Reaktion bricht, ist ein
\term{primärer Isotopeneffekt}, und Gl.~\ref{eq-ch27-act-kie} ist seine Obergrenze, wenn nur die
Valenzschwingung ihre Nullpunktsenergie verliert und kein Tunneleffekt auftritt. Ein
\term{sekundärer Isotopeneffekt}, mit dem Isotop an einer Bindung, die nicht bricht, entsteht aus
Schwingungen, die der Komplex behält, nur etwas verändert, und ist daher viel kleiner.
```
Proposed:
```tex
Ein Isotopeneffekt, der auftritt, wenn die Bindung zum Isotop in der Reaktion bricht, ist ein
\term{primärer Isotopeneffekt}. Gleichung~\ref{eq-ch27-act-kie} ist seine Obergrenze, wenn nur die
Valenzschwingung ihre Nullpunktsenergie verliert und kein Tunneleffekt auftritt. Ein
\term{sekundärer Isotopeneffekt} tritt auf, wenn das Isotop an einer Bindung sitzt, die nicht bricht. Er
entsteht aus Schwingungen, die der Komplex nur etwas verändert behält, und ist daher viel kleiner.
```
Reason: the second definition hides in a "mit"-insertion between subject and verb, and "nur etwas verändert"
trails after the relative clause; the first sentence chains definition and limit with ", und".

**F70** · Where: ch27_02.tex:268–273 · Severity: should-fix · Pattern: G
Now:
```tex
Gesucht ist eine Abschätzung des größten primären Isotopeneffekts für das Brechen einer
\mbox{C--H}-Bindung bei \SI{\val{s272-w-T}}{\kelvin} aus der symmetrischen
\mbox{C--H}-Valenzschwingung von Methan, $\tilde\nu(\text{C--H})=\SI{\val{s272-nu-ch}}{\per\centi\metre}$,
und ihr Vergleich mit dem gemessenen Wert
$k_\mathrm{H}/k_\mathrm{D}=\val{s272-w-meas}\pm\val{s272-w-meas-unc}$ für die Reaktionen von OH mit
$\mathrm{C_2H_6}$ und mit $\mathrm{C_2D_6}$ bei derselben Temperatur.
```
Proposed:
```tex
Der größte primäre Isotopeneffekt für das Brechen einer
\mbox{C--H}-Bindung bei \SI{\val{s272-w-T}}{\kelvin} ist aus der symmetrischen
\mbox{C--H}-Valenzschwingung von Methan ($\tilde\nu(\text{C--H})=\SI{\val{s272-nu-ch}}{\per\centi\metre}$)
abzuschätzen und mit dem gemessenen Wert
$k_\mathrm{H}/k_\mathrm{D}=\val{s272-w-meas}\pm\val{s272-w-meas-unc}$ für die Reaktionen von OH mit
$\mathrm{C_2H_6}$ und mit $\mathrm{C_2D_6}$ bei derselben Temperatur zu vergleichen.
```
Reason: "Gesucht ist eine Abschätzung … und ihr Vergleich": two nominalizations, 50 words without a full verb.

**F71** · Where: ch27_02.tex:317–318 · Severity: suggestion · Pattern: B
Now:
```tex
$\tilde\nu(\text{C--D})$ liegt \val{s272-nu-cd-pct}\,\% über der gemessenen symmetrischen
Valenzschwingung von $\mathrm{CD_4}$, \SI{\val{s272-nu-cd-meas}}{\per\centi\metre}.
```
Proposed:
```tex
$\tilde\nu(\text{C--D})$ liegt \val{s272-nu-cd-pct}\,\% über der gemessenen symmetrischen
Valenzschwingung von $\mathrm{CD_4}$ (\SI{\val{s272-nu-cd-meas}}{\per\centi\metre}).
```
Reason: formula and value side by side with only a comma (§3a).

**F72** · Where: ch27_02.tex:334–337 · Severity: suggestion · Pattern: B
Now:
```tex
Seine empfohlene
Anpassung über \val{s272-e-Tlo}--\SI{\val{s272-e-Thi}}{\kelvin},
$k_\mathrm{H}/k_\mathrm{D}=\val{s272-e-A}\exp(\SI{\val{s272-e-B}}{\kelvin}/T)$, ist in
Abbildung~\ref{fig-ch27-act-temp} eine Gerade, die bei jeder Temperatur unter der Grenze verläuft und
```
Proposed:
```tex
Seine empfohlene
Anpassung über \val{s272-e-Tlo}--\SI{\val{s272-e-Thi}}{\kelvin} lautet
$k_\mathrm{H}/k_\mathrm{D}=\val{s272-e-A}\exp(\SI{\val{s272-e-B}}{\kelvin}/T)$. In
Abbildung~\ref{fig-ch27-act-temp} ist sie eine Gerade, die bei jeder Temperatur unter der Grenze verläuft und
```
Reason: a formula apposition between subject and verb; two statements in one sentence.

**F73** · Where: ch27_02.tex:347–351 · Severity: suggestion · Pattern: D
Now:
```tex
  $1000\ \mathrm{K}/T$. Durchgezogen, die Grenze aus
  Gl.~\ref{eq-ch27-act-kie}, berechnet aus der \mbox{C--H}- und der \mbox{C--D}-Valenzschwingung von
  Beispiel~\ref{ex-ch27-act-kie}; gestrichelt, die empfohlene Anpassung an das gemessene Verhältnis
  für die Reaktionen von OH mit $\mathrm{C_2H_6}$ und $\mathrm{C_2D_6}$ über ihren Messbereich;
  Quadrat, der bei \SI{\val{s272-w-T}}{\kelvin} gemessene Wert mit seiner Unsicherheit.}
```
Proposed:
```tex
  $1000\ \mathrm{K}/T$. Durchgezogene Linie: die Grenze aus
  Gl.~\ref{eq-ch27-act-kie}, berechnet aus der \mbox{C--H}- und der \mbox{C--D}-Valenzschwingung von
  Beispiel~\ref{ex-ch27-act-kie}; gestrichelte Linie: die empfohlene Anpassung an das gemessene Verhältnis
  für die Reaktionen von OH mit $\mathrm{C_2H_6}$ und $\mathrm{C_2D_6}$ über ihren Messbereich;
  Quadrat: der bei \SI{\val{s272-w-T}}{\kelvin} gemessene Wert mit seiner Unsicherheit.}
```
Reason: "Durchgezogen, die Grenze" copies the English legend style "Solid, the limit"; a colon key is German usage.

**F74** · Where: ch27_02.tex:373–374 · Severity: suggestion · Pattern: A
Now:
```tex
Energie fehlt, um die Passhöhe zu erreichen, können dennoch hinübergelangen, sodass mehr Paare die
Barriere überwinden, als die Zählung auf der Passhöhe vorhersagt, und $\kappa$ steigt über 1.
```
Proposed:
```tex
Energie fehlt, um die Passhöhe zu erreichen, können dennoch hinübergelangen. Dann überwinden mehr Paare die
Barriere, als die Zählung auf der Passhöhe vorhersagt, und $\kappa$ steigt über 1.
```
Reason: relative, infinitive, "sodass", "als" and ", und" clauses in one sentence.

**F75** · Where: ch27_02.tex:383 · Severity: should-fix · Pattern: B
Now:
```tex
\val{s272-slo-ratio}-mal so groß wie die Nullpunktsgrenze bei dieser Temperatur, \val{s272-sl-kie}.
```
Proposed:
```tex
\val{s272-slo-ratio}-mal so groß wie die Nullpunktsgrenze von \val{s272-sl-kie} bei dieser Temperatur.
```
Reason: the value names the limit but stands last, after "Temperatur" (§3c); it reads as the temperature.

**F76** · Where: ch27_02.tex:386–388 · Severity: should-fix · Pattern: E
Now:
```tex
wie bei einer \mbox{C--H}-Valenzschwingung. Zusammen mit der kleinen Aktivierungsenergie, die
Abschnitt~\ref{sec-ch15-tunneling} angegeben hat, gilt ein Effekt, der derart weit über der Grenze
liegt, wie schon in jenem Abschnitt als Zeichen dafür, dass Wasserstoff tunnelt.
```
Proposed:
```tex
wie bei einer \mbox{C--H}-Valenzschwingung. Ein Effekt, der so weit über der Grenze liegt, gilt
zusammen mit der kleinen Aktivierungsenergie aus Abschnitt~\ref{sec-ch15-tunneling} wie schon dort
als Zeichen dafür, dass Wasserstoff tunnelt.
```
Reason: "gilt …, wie schon in jenem Abschnitt als Zeichen" splits "gilt … als"; "die Abschnitt … angegeben hat"
leaves subject and object unmarked.

**F77** · Where: ch27_02.tex:396–397 · Severity: suggestion · Pattern: B
Now:
```tex
Verhältnis der präexponentiellen Faktoren, ein Muster, das Nullpunktsenergien nicht hervorbringen
können.
```
Proposed:
```tex
Verhältnis der präexponentiellen Faktoren. Ein solches Muster können Nullpunktsenergien nicht
hervorbringen.
```
Reason: trailing apposition "ein Muster, das …" after the clause.

**F78** · Where: ch27_02.tex:404–405 · Severity: suggestion · Pattern: F
Now:
```tex
breiten Pass oder dort, wo Stöße mit Lösungsmittelmolekülen den Komplex anstoßen, während er nahe
der Passhöhe ist, kehren manche Komplexe um und überqueren sie erneut.
```
Proposed:
```tex
breiten Pass oder dort, wo Lösungsmittelmoleküle den Komplex nahe der Passhöhe anstoßen, kehren
manche Komplexe um und überqueren sie erneut.
```
Reason: "Stöße … anstoßen" repeats the stem; the "während" clause lengthens the opener before the verb.

**F79** · Where: ch27_02.tex:410–411 · Severity: suggestion · Pattern: D
Now:
```tex
Die zweite Annahme ist, dass die Reaktanten unter ihren eigenen Zuständen im thermischen
Gleichgewicht bleiben, während Komplexe abgezogen werden.
```
Proposed:
```tex
Die zweite Annahme ist, dass die Besetzung der Zustände der Reaktanten im thermischen
Gleichgewicht bleibt, während Komplexe abgezogen werden.
```
Reason: "unter ihren eigenen Zuständen im Gleichgewicht" renders "among their own states"; German speaks of the
population (Besetzung, locked term) of the states (see "For OS").

**F80** · Where: ch27_02.tex:412–414 · Severity: suggestion · Pattern: A
Now:
```tex
Energiereiche Moleküle
reagieren schneller, als Stöße sie ersetzen, die oberen Niveaus enthalten weniger als ihren
Boltzmann-Anteil, und die Geschwindigkeitskonstante fällt unter ihren Hochdruckgrenzwert; das ist der
```
Proposed:
```tex
Energiereiche Moleküle
reagieren schneller, als Stöße sie ersetzen. Die oberen Niveaus enthalten dann weniger als ihren
Boltzmann-Anteil, und die Geschwindigkeitskonstante fällt unter ihren Hochdruckgrenzwert; das ist der
```
Reason: three main clauses and a semicolon tail; the first comma splice hides the cause.

### ch27_01_practice.tex

**F81** · Where: ch27_01_practice.tex:14–17 · Severity: suggestion · Pattern: F
Now:
```tex
$\mathrm{F{\cdots}H{\cdots}H}$ mit der zur Veranschaulichung gewählten Geometrie
$r(\mathrm{F{\cdots}H})=\SI{\val{s271-p2-rFH}}{\nano\metre}$
und $r(\mathrm{H{\cdots}H})=\SI{\val{s271-p2-rHH}}{\nano\metre}$ (für diese Aufgabe gewählt, nicht
einer Rechnung entnommen)
```
Proposed:
```tex
$\mathrm{F{\cdots}H{\cdots}H}$ mit der Geometrie
$r(\mathrm{F{\cdots}H})=\SI{\val{s271-p2-rFH}}{\nano\metre}$
und $r(\mathrm{H{\cdots}H})=\SI{\val{s271-p2-rHH}}{\nano\metre}$ (zur Veranschaulichung für diese Aufgabe gewählt, nicht
einer Rechnung entnommen)
```
Reason: "gewählten … (für diese Aufgabe gewählt" says "chosen" twice in one phrase.

**F82** · Where: ch27_01_practice.tex:35–38 · Severity: suggestion · Pattern: C
Now:
```tex
größere Moleküle an. Schätzen Sie als Modellfall den sterischen Faktor einer Reaktion zwischen zwei
nichtlinearen Molekülen ab, die einen nichtlinearen Komplex mit einem einzigen Pass bildet, wenn jede
Rotation der Reaktanten wie beim Methan $\Theta_\mathrm{R}=\SI{\val{s271-th-CH4}}{\kelvin}$ hat und
die neuen Schwingungen steif sind.
```
Proposed:
```tex
größere Moleküle an. Als Modellfall bilde eine Reaktion zwischen zwei nichtlinearen Molekülen einen
nichtlinearen Komplex mit einem einzigen Pass; jede Rotation der Reaktanten habe wie beim Methan
$\Theta_\mathrm{R}=\SI{\val{s271-th-CH4}}{\kelvin}$, und die neuen Schwingungen seien steif. Schätzen
Sie den sterischen Faktor dieser Reaktion ab.
```
Reason: the relative clause after "ab" must be matched to "Reaktion" past "Molekülen", and a "wenn" clause follows;
the subjunctive premises are the usual German task form.

### ch27_01_solutions.tex

**F83** · Where: ch27_01_solutions.tex:34–38 · Severity: suggestion · Pattern: E
Now:
```tex
Die Summe aus molarer Masse mal Quadrat des
Abstands vom Schwerpunkt über die drei Atome ergibt
\SI{\val{s271-p2-Imol}}{\gram\per\mole\nano\metre\squared}, also ist
$I=\val{s271-p2-Ig}\times10^{\val{s271-p2-I-e}}\ \mathrm{kg\,m^2}$ pro Komplex, nach Division durch
$N_\mathrm{A}$ und Umrechnung der Einheiten.
```
Proposed:
```tex
Summiert man über die drei Atome die molare Masse mal das Quadrat des
Abstands vom Schwerpunkt, so ergibt sich
\SI{\val{s271-p2-Imol}}{\gram\per\mole\nano\metre\squared}. Nach Division durch
$N_\mathrm{A}$ und Umrechnung der Einheiten ist also
$I=\val{s271-p2-Ig}\times10^{\val{s271-p2-I-e}}\ \mathrm{kg\,m^2}$ pro Komplex.
```
Reason: "Die Summe aus … über die drei Atome" is nominal, and the step that produces the result trails after it.

**F84** · Where: ch27_01_solutions.tex:79 · Severity: suggestion · Pattern: A
Now:
```tex
${}=\val{s271-p5-ql-m}\times10^{\val{s271-p5-ql-e}}$, und mit steifen neuen Schwingungen und einem
```
Proposed:
```tex
${}=\val{s271-p5-ql-m}\times10^{\val{s271-p5-ql-e}}$. Mit steifen neuen Schwingungen und einem
```
Reason: the sentence runs from "Jede verlorene Rotation" through three results to the final $P$ without a stop.

**F85** · Where: ch27_01_solutions.tex:128–129 · Severity: suggestion · Pattern: C
Now:
```tex
Die Frequenz ist ein Hilfsmittel des Zählens, das nur auftritt, um
sich wegzukürzen.
```
Proposed:
```tex
Die Frequenz ist ein Hilfsmittel beim Zählen; sie tritt nur auf, um
sich wegzukürzen.
```
Reason: "das" can point to "Hilfsmittel" or to "Zählens" (both neuter).

**F86** · Where: ch27_01_solutions.tex:136–137 · Severity: suggestion · Pattern: D
Now:
```tex
Rotationszustandssumme proportional zum Trägheitsmoment ist, ist sie um das Verhältnis
$\val{s271-p2-I-m}/\val{s271-c2-I2-m}=\val{s271-c2-ratio}$ kleiner als der Zwei-Atom-Wert.
```
Proposed:
```tex
Rotationszustandssumme proportional zum Trägheitsmoment ist, ist sie kleiner als der Zwei-Atom-Wert;
das Verhältnis beträgt $\val{s271-p2-I-m}/\val{s271-c2-I2-m}=\val{s271-c2-ratio}$.
```
Reason: "um das Verhältnis … kleiner" renders "smaller by the ratio" and reads as a subtraction.

**F87** · Where: ch27_01_solutions.tex:154–155 · Severity: suggestion · Pattern: E
Now:
```tex
Zählung und verschlechtert die andere; das weist auf die weichen Deformationsschwingungen des
lockeren Komplexes aus Fluor und Methan als das Wichtigste hin, was dort fehlt.
```
Proposed:
```tex
Zählung und verschlechtert die andere; das weist darauf hin, dass dort vor allem die weichen
Deformationsschwingungen des lockeren Komplexes aus Fluor und Methan fehlen.
```
Reason: "weist auf … als das Wichtigste hin, was dort fehlt" spans the bracket over a long noun phrase.

### ch27_02_practice.tex

**F88** · Where: ch27_02_practice.tex:15 · Severity: suggestion · Pattern: B
Now:
```tex
aus Abschnitt~\ref{sec-ch11-collisions}, $E_\mathrm{a}=\Delta^\ddagger H+RT$ und
```
Proposed:
```tex
aus Abschnitt~\ref{sec-ch11-collisions}: $E_\mathrm{a}=\Delta^\ddagger H+RT$ und
```
Reason: the formulas name "die Beziehungen" but follow the section reference; a colon makes them the content.

**F89** · Where: ch27_02_practice.tex:33–34 · Severity: suggestion · Pattern: G
Now:
```tex
\mbox{O--H}-Gruppe, und der Ersatz dieses Wasserstoffs durch Deuterium prüft, ob der Schritt die
Geschwindigkeit begrenzt.
```
Proposed:
```tex
\mbox{O--H}-Gruppe. Ersetzt man diesen Wasserstoff durch Deuterium, so lässt sich prüfen, ob der Schritt die
Geschwindigkeit begrenzt.
```
Reason: "der Ersatz … prüft" makes a nominalization the agent of a test.

**F90** · Where: ch27_02_practice.tex:65–66 · Severity: suggestion · Pattern: B
Now:
```tex
\challengeitem{chl-ch27-act-cd4}{Eine Datenbewertung gibt die Geschwindigkeitskonstanten von OH mit
Methan und mit Methan-$d_4$ an als
```
Proposed:
```tex
\challengeitem{chl-ch27-act-cd4}{Eine Datenbewertung gibt für die Geschwindigkeitskonstanten von OH mit
Methan und mit Methan-$d_4$ die folgenden Ausdrücke an:
```
Reason: "gibt … an als" followed by two long formulas leaves the "als" phrase outside the verb bracket.

**F91** · Where: ch27_02_practice.tex:73–74 · Severity: suggestion · Pattern: B
Now:
```tex
Valenzschwingungen von $\mathrm{CH_4}$, \SI{\val{s272-nu-ch}}{\per\centi\metre}, und von
$\mathrm{CD_4}$, \SI{\val{s272-nu-cd-meas}}{\per\centi\metre}, die Nullpunktsgrenze von
```
Proposed:
```tex
Valenzschwingungen von $\mathrm{CH_4}$ (\SI{\val{s272-nu-ch}}{\per\centi\metre}) und von
$\mathrm{CD_4}$ (\SI{\val{s272-nu-cd-meas}}{\per\centi\metre}) die Nullpunktsgrenze von
```
Reason: formula, comma, value, comma, then the object: §3a; parentheses keep the object visible.

### ch27_02_solutions.tex

**F92** · Where: ch27_02_solutions.tex:35 · Severity: suggestion · Pattern: D
Now:
```tex
Annahme, dass die Reaktanten unter ihren eigenen Zuständen im thermischen Gleichgewicht bleiben; nur
```
Proposed:
```tex
Annahme, dass die Besetzung der Zustände der Reaktanten im thermischen Gleichgewicht bleibt; nur
```
Reason: same calque as F79; the two places should read alike.

**F93** · Where: ch27_02_solutions.tex:44–45 · Severity: suggestion · Pattern: B
Now:
```tex
$E_\mathrm{a}=R\times\SI{\val{s272-q-EoR}}{\kelvin}=\SI{\val{s272-p2-Ea}}{\kilo\joule\per\mole}$, mit
einer zusätzlichen Stelle mitgeführt, und $2RT=\SI{\val{s272-2RT}}{\kilo\joule\per\mole}$ ergibt
```
Proposed:
```tex
$E_\mathrm{a}=R\times\SI{\val{s272-q-EoR}}{\kelvin}=\SI{\val{s272-p2-Ea}}{\kilo\joule\per\mole}$ (mit
einer zusätzlichen Stelle mitgeführt) und $2RT=\SI{\val{s272-2RT}}{\kilo\joule\per\mole}$ ergibt
```
Reason: "Mit X, mit einer …, und Y ergibt" reads as three "mit" items; the guard-figure note is a parenthesis.

**F94** · Where: ch27_02_solutions.tex:117–118 · Severity: suggestion · Pattern: F
Now:
```tex
In Gl.~\ref{eq-ch27-act-bimol} wächst der
Faktor $1/c^\circ$ um den Faktor \val{s272-cm3L}, während
```
Proposed:
```tex
In Gl.~\ref{eq-ch27-act-bimol} wächst
$1/c^\circ$ um den Faktor \val{s272-cm3L}, während
```
Reason: "der Faktor … um den Faktor" in one clause.

**F95** · Where: ch27_02_solutions.tex:137 · Severity: suggestion · Pattern: F
Now:
```tex
(c) Beide stimmen bei beiden Temperaturen eng überein.
```
Proposed:
```tex
(c) Grenze und empfohlenes Verhältnis stimmen bei beiden Temperaturen eng überein.
```
Reason: "Beide … beiden" with different referents.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 3 | 10 | 13 |
| B trailing appositions, formulas or values misplaced (§3c, §3a) | 16 | 20 | 36 |
| C nested relatives, participle chains, ambiguous relative pronouns | 9 | 7 | 16 |
| D calques | 1 | 13 | 14 |
| E English information order | 1 | 6 | 7 |
| F the same stem twice | 0 | 5 | 5 |
| G nominal style | 3 | 1 | 4 |
| **Total** | **33** | **62** | **95** |

By file: ch27_opener 0; ch27_01 44 (17 should-fix); ch27_02 36 (16 should-fix); ch27_01_practice 2;
ch27_01_solutions 5; ch27_02_practice 4; ch27_02_solutions 4 (no should-fix in practice or solutions).

Paragraphs: 123 units (prose blocks of the two sections and the opener, with the key ideas, captions, long
descriptions, boxes, table notes and the steps of the two worked examples counted as their own units, and each
practice item and solution counted once; counted by script). 27 contain at least one should-fix: **22.0 %**. With
suggestions, 69 units (56.1 %) carry a flag.

Not flagged on purpose: short "die die" relatives whose verb number fixes the subject (for example "Rotationen, die
die Reaktanten aufgeben"); "Gesucht ist" itself (the book's example form; only the "und sein Vergleich" tail is
flagged); the chapter opener, which reads naturally; the "wir"/"Sie" register; locked terms ("Passhöhe",
"Übergangsbereich", "Hochdruckgrenzwert"); and the many sentences I would merely phrase differently.

## Verdict

Chapter 27 is correct, terminologically clean German, and its derivations, the Math notes and most solutions read
as written by a German physical chemist. The text is denser than Chapter 10 and the English structure shows more
often in the main text: about one paragraph in five carries a should-fix (Chapter 10: one in six), mostly formulas
and values placed after the verb or the section reference (§3c) and chains of three or four clauses. Every
should-fix lies in the two sections; the practice items and solutions need only suggestions. Prominent in this
chapter is the relative pronoun that can be read as subject or object ("die die Stoßtheorie $E_\mathrm{min}$
nennt", "die Abschnitt … angegeben hat", "die die steife Torsion auseinanderhält"); twelve flags remove one.

## For OS

Every rewrite was checked against `book/src/ch27_*.tex`; each keeps all statements, conditions, signs and numbers.
Two proposals change a word as well as the structure, and OS may prefer to decide them:

1. F19: "durch die Barriere hindurchsickert" → "durch die Barriere tunnelt". The English says "leaks through"; the
   German term is named one sentence later, so "tunnelt" anticipates it slightly.
2. F79 and F92: "die Reaktanten bleiben unter ihren eigenen Zuständen im thermischen Gleichgewicht" → "die
   Besetzung der Zustände der Reaktanten bleibt im thermischen Gleichgewicht". Same physics, stated through the
   locked term "Besetzung"; both places should change together.

Connectives added where the English carries the link by word order: "Zudem" (F11), "Dann" (F74), "dann" (F80),
"Damit" (F33), "Dabei" (F29, F58, F63), "so bei" (F41).
