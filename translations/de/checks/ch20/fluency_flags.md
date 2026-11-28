# Fluency flags, Chapter 20 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, version 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`)
- Date: 2026-11-24
- Rules read in full: `translations/de/agents/checker_fluency_de.md`, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/spec/termbase_de_book.md` (sections A, D, F,
  G, H, I; B and C hold no Chapter 20 terms), CLAUDE.md rules 1–3, `translations/de/checks/ch10/fluency_sample_os.md`
  (pronoun rule); `translations/de/checks/ch10/fluency_flags.md` as the format model
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch20_opener.tex`,
  `ch20_01.tex` … `ch20_04.tex`, `ch20_01_practice.tex` … `ch20_04_practice.tex`, `ch20_01_solutions.tex` …
  `ch20_04_solutions.tex`; English counterparts in `book/src/`. `ch20_04.tex` carried uncommitted edits (decisions
  agent) when read; the flags quote it as found.
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\term` and math is kept; no number is typed.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains and pronouns that can point to two nouns or be read as
  subject or object; (D) calques; (E) English information order; (F) the same stem or word twice; (G) nominal style.

## Flags

### ch20_opener.tex

**F1** · Where: ch20_opener.tex:5–6 · Severity: suggestion · Pattern: B
Now:
```tex
bestimmt, mit
Abweichungen vom Experiment von höchstens einem Pikometer und etwa einem Prozent.
```
Proposed:
```tex
bestimmt. Die
Abweichungen vom Experiment betragen höchstens ein Pikometer und etwa ein Prozent.
```
Reason: the result trails after the verb as a "mit" tail; the opener's first sentence reads better in two.

**F2** · Where: ch20_opener.tex:7–9 · Severity: should-fix · Pattern: A
Now:
```tex
Dieses Kapitel zeigt, was eine solche Rechnung
voraussetzt, von den Orbitalen, mit denen sie arbeitet, bis zu dem Feld, das jedes Elektron spürt, und
wie wir entscheiden, ob wir ihren Ergebnissen trauen können.
```
Proposed:
```tex
Dieses Kapitel zeigt, was eine solche Rechnung
voraussetzt, von den Orbitalen, mit denen sie arbeitet, bis zu dem Feld, das jedes Elektron spürt.
Es zeigt auch, wie wir entscheiden, ob wir ihren Ergebnissen trauen können.
```
Reason: "und wie wir entscheiden" comes after a 20-word "von … bis" insertion; the reader has lost "zeigt".

### ch20_01.tex

**F3** · Where: ch20_01.tex:8–9 · Severity: suggestion · Pattern: B
Now:
```tex
zwei gleiche freie Elektronenpaare, oft als
zwei „Hasenohren“ über und unter der Molekülebene gezeichnet.
```
Proposed:
```tex
zwei gleiche freie Elektronenpaare; oft werden sie als
zwei „Hasenohren“ über und unter der Molekülebene gezeichnet.
```
Reason: trailing participle phrase after the object, as in the English.

**F4** · Where: ch20_01.tex:22 · Severity: suggestion · Pattern: A
Now:
```tex
zurückzulassen, und im Orbitalbild hat jeder dieser Zustände sein Loch in einem delokalisierten
```
Proposed:
```tex
zurückzulassen. Im Orbitalbild hat jeder dieser Zustände sein Loch in einem delokalisierten
```
Reason: a new statement with a new subject is chained to a 25-word sentence with ", und".

**F5** · Where: ch20_01.tex:33–34 · Severity: suggestion · Pattern: B
Now:
```tex
gibt für jede Bande die vertikale
Ionisierungsenergie an, die Energie in ihrem Maximum.
```
Proposed:
```tex
gibt für jede Bande die vertikale
Ionisierungsenergie an, also die Energie in ihrem Maximum.
```
Reason: the bare apposition after the verb particle reads as a new item; "also" marks it as an explanation.

**F6** · Where: ch20_01.tex:35–37 · Severity: should-fix · Pattern: E
Now:
```tex
wo sie im neutralen Molekül saßen, anders als bei den Energien aus
Abschnitt~\ref{sec-ch19-diatomics}, die jeweils das tiefste Schwingungsniveau eines Ionenzustands
erreichen.
```
Proposed:
```tex
wo sie im neutralen Molekül saßen. Die Energien aus
Abschnitt~\ref{sec-ch19-diatomics} erreichen dagegen jeweils das tiefste Schwingungsniveau eines
Ionenzustands.
```
Reason: the contrast "anders als bei …" with its own relative clause hangs on a sentence that is already complete.

**F7** · Where: ch20_01.tex:64 · Severity: suggestion · Pattern: B
Now:
```tex
Das Orbital bleibt allein am Sauerstoff, ein freies Elektronenpaar.
```
Proposed:
```tex
Das Orbital bleibt allein am Sauerstoff; es ist ein freies Elektronenpaar.
```
Reason: trailing nominative apposition without a reference noun.

**F8** · Where: ch20_01.tex:65–66 · Severity: suggestion · Pattern: C
Now:
```tex
H--O--H-Winkels, mit etwas 2s
gemischt und schwach an beide Wasserstoffatome gebunden.
```
Proposed:
```tex
H--O--H-Winkels. Es enthält etwas beigemischtes 2s
und ist schwach an beide Wasserstoffatome gebunden.
```
Reason: two trailing participles after the angle; a reader first attaches them to the "Winkelhalbierende".

**F9** · Where: ch20_01.tex:70 · Severity: suggestion · Pattern: C
Now:
```tex
Die beiden tieferen Orbitale sind es, die die Wasserstoffatome am Sauerstoffatom halten.
```
Proposed:
```tex
Die Wasserstoffatome werden von den beiden tieferen Orbitalen am Sauerstoffatom gehalten.
```
Reason: the English cleft "are the ones that" leaves "sind es, die die"; the passive avoids it without an ambiguous "die".

**F10** · Where: ch20_01.tex:70–73 · Severity: should-fix · Pattern: C
Now:
```tex
Das dritte
Orbital von oben kombiniert das 2p-Orbital des Sauerstoffs, das in der Ebene liegt, parallel zur
Verbindungslinie der Wasserstoffatome, mit den beiden 1s-Orbitalen des Wasserstoffs mit
entgegengesetztem Vorzeichen.
```
Proposed:
```tex
Das dritte
Orbital von oben kombiniert das 2p-Orbital des Sauerstoffs, das in der Ebene parallel zur
Verbindungslinie der Wasserstoffatome liegt, mit den beiden 1s-Orbitalen des Wasserstoffs; diese
tragen entgegengesetzte Vorzeichen.
```
Reason: "parallel zur …" dangles after the relative clause, and "mit … mit" leaves open what has the opposite sign.

**F11** · Where: ch20_01.tex:86–87 · Severity: suggestion · Pattern: F
Now:
```tex
und selbst $1\mathrm{b}_1$, das aus Symmetriegründen auf den Sauerstoff beschränkt ist, ist ein
Orbital des Moleküls mit einer eigenen Energie.
```
Proposed:
```tex
und selbst $1\mathrm{b}_1$ ist ein Orbital des Moleküls mit einer eigenen Energie, obwohl es aus
Symmetriegründen auf den Sauerstoff beschränkt ist.
```
Reason: "ist, ist" across the relative clause; the main statement should come first.

**F12** · Where: ch20_01.tex:107–108 · Severity: suggestion · Pattern: B
Now:
```tex
Das lokalisierte Bild
des Wassers verwendet vier davon, zwei O--H-Bindungsorbitale
```
Proposed:
```tex
Das lokalisierte Bild
des Wassers verwendet vier davon: zwei O--H-Bindungsorbitale
```
Reason: the list after the verb is an English trailing apposition; a colon introduces it.

**F13** · Where: ch20_01.tex:129 · Severity: suggestion · Pattern: F
Now:
```tex
(Abschnitt~\ref{sec-ch14-operators}), wie \ref{prc-ch20-hyb-ortho} zeigt.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch14-operators}); \ref{prc-ch20-hyb-ortho} zeigt das.
```
Reason: "Wie ψ₁ und ψ₂ … wie Ü20.4 zeigt" uses "wie" twice in two senses in one sentence.

**F14** · Where: ch20_01.tex:142–143 · Severity: suggestion · Pattern: E
Now:
```tex
Im Orbitalbild bleibt auch die Mehrelektronenwellenfunktion unverändert, höchstens bis
auf ihr Vorzeichen, und ebenso jede daraus berechnete Eigenschaft.
```
Proposed:
```tex
Im Orbitalbild bleibt auch die Mehrelektronenwellenfunktion bis auf höchstens ihr
Vorzeichen unverändert, ebenso jede daraus berechnete Eigenschaft.
```
Reason: the qualification trails after "unverändert" as an English afterthought.

**F15** · Where: ch20_01.tex:144–146 · Severity: suggestion · Pattern: A
Now:
```tex
(Abschnitt~\ref{sec-ch18-pauli}), und eine Determinante
behält ihren Wert bis auf das Vorzeichen, wenn ihre Orbitale durch orthonormale Kombinationen ihrer
selbst ersetzt werden.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch18-pauli}). Eine Determinante
behält ihren Wert bis auf das Vorzeichen, wenn wir ihre Orbitale durch orthonormale Kombinationen
dieser Orbitale ersetzen.
```
Reason: a general rule chained to a definition with ", und"; "Kombinationen ihrer selbst" is a stiff calque of "of themselves".

**F16** · Where: ch20_01.tex:151–152 · Severity: should-fix · Pattern: B
Now:
```tex
Dieser Schritt mischt sie mit ungleichen Gewichten, ein Basiswechsel, für den
Gl.~\ref{eq-ch20-hyb-density} weiterhin gilt (\ref{chl-ch20-hyb-rotate}).
```
Proposed:
```tex
Dieser Schritt mischt sie mit ungleichen Gewichten. Er ist ein Basiswechsel, für den
Gl.~\ref{eq-ch20-hyb-density} weiterhin gilt (\ref{chl-ch20-hyb-rotate}).
```
Reason: ", ein Basiswechsel, für den" is the trailing apposition the role file names; it seems to rename "Gewichten".

**F17** · Where: ch20_01.tex:161–162 · Severity: suggestion · Pattern: A
Now:
```tex
etwa so, dass jedes Orbital möglichst kompakt ist, und verschiedene
Kriterien ergeben
```
Proposed:
```tex
etwa so, dass jedes Orbital möglichst kompakt ist. Verschiedene
Kriterien ergeben
```
Reason: the consequence is chained to the "dass" clause; a German reader first reads it as part of the criterion.

**F18** · Where: ch20_01.tex:166–168 · Severity: suggestion · Pattern: D
Now:
```tex
und diese
Übertragbarkeit ist der Grund, warum die mittleren Bindungsenthalpien aus
Abschnitt~\ref{sec-ch03-formation} funktionieren.
```
Proposed:
```tex
und diese
Übertragbarkeit ist der Grund, warum die mittleren Bindungsenthalpien aus
Abschnitt~\ref{sec-ch03-formation} brauchbar sind.
```
Reason: "Bindungsenthalpien funktionieren" renders "bond enthalpies work".

**F19** · Where: ch20_01.tex:168–170 · Severity: suggestion · Pattern: B
Now:
```tex
Die mittlere C--H-Bindungsenthalpie des Methans,
\SI{\val{s201-bCH-me}}{\kilo\joule\per\mole}, unterscheidet sich von der größerer Alkane um nur
\SI{\val{s201-bCH-spread}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
Im Methan beträgt die mittlere C--H-Bindungsenthalpie
\SI{\val{s201-bCH-me}}{\kilo\joule\per\mole}; in größeren Alkanen weicht sie davon um nur
\SI{\val{s201-bCH-spread}}{\kilo\joule\per\mole} ab.
```
Reason: a value in commas between subject and verb (OS's R_H example, P3).

**F20** · Where: ch20_01.tex:185–187 · Severity: suggestion · Pattern: D
Now:
```tex
Es misst Energien und findet daher die
\SI{\val{s201-gap}}{\electronvolt} zwischen $1\mathrm{b}_1$ und $3\mathrm{a}_1$ statt zweier gleicher
freier Elektronenpaare.
```
Proposed:
```tex
Es misst Energien und findet daher zwischen $1\mathrm{b}_1$ und $3\mathrm{a}_1$ einen Abstand von
\SI{\val{s201-gap}}{\electronvolt} statt zweier gleicher
freier Elektronenpaare.
```
Reason: "findet die 1,4 eV" renders "finds the 1.4 eV"; German needs the noun the value belongs to.

**F21** · Where: ch20_01.tex:196–198 · Severity: should-fix · Pattern: C
Now:
```tex
sondern
stellt eine Frage, die nur die delokalisierten Orbitale beantworten, nämlich wie viel Energie es
kostet, ein Elektron zu entfernen.
```
Proposed:
```tex
sondern
stellt eine Frage, auf die nur die delokalisierten Orbitale eine Antwort geben: wie viel Energie es
kostet, ein Elektron zu entfernen.
```
Reason: in "eine Frage, die nur die … beantworten" the first "die" reads as subject until the plural verb arrives.

**F22** · Where: ch20_01.tex:209–210 · Severity: suggestion · Pattern: B
Now:
```tex
$f_\mathrm{s}$ haben, den Anteil des 2s-Orbitals, den es enthält (Abschnitt~\ref{sec-ch19-pairbond} gab
ihn in Prozent an),
```
Proposed:
```tex
$f_\mathrm{s}$ haben, also einen beliebigen Anteil des 2s-Orbitals (Abschnitt~\ref{sec-ch19-pairbond} gab
ihn in Prozent an). Es lautet dann
```
Reason: "den Anteil …, den es enthält" is a second trailing apposition, and the displayed formula for φ₁ then hangs on a comma.

**F23** · Where: ch20_01.tex:292–293 · Severity: suggestion · Pattern: B
Now:
```tex
Vulkane stoßen Schwefelwasserstoff aus, das Gas, das faulen Eiern ihren Geruch
gibt.
```
Proposed:
```tex
Vulkane stoßen Schwefelwasserstoff aus; dieses Gas gibt faulen Eiern ihren
Geruch.
```
Reason: ", das Gas, das" after the verb particle is a trailing apposition with a relative clause.

**F24** · Where: ch20_01.tex:298–301 · Severity: should-fix · Pattern: A
Now:
```tex
Der gemessene H--S--H-Winkel liegt nahe am rechten Winkel zwischen zwei p-Orbitalen,
und Gl.~\ref{eq-ch20-hyb-angle} lässt den bindenden S--H-Hybridorbitalen entsprechend nur einen
s-Charakter von \val{s201-fs-h2s}, sodass die Bindungen fast ganz durch 3p-Orbitale des Schwefels
beschrieben werden.
```
Proposed:
```tex
Der gemessene H--S--H-Winkel liegt nahe am rechten Winkel zwischen zwei p-Orbitalen.
Entsprechend lässt Gl.~\ref{eq-ch20-hyb-angle} den bindenden S--H-Hybridorbitalen nur einen
s-Charakter von \val{s201-fs-h2s}; die Bindungen werden also fast ganz durch 3p-Orbitale des Schwefels
beschrieben.
```
Reason: observation, inference and consequence in one 45-word ", und … sodass" chain; "entsprechend" sits mid-clause.

**F25** · Where: ch20_01.tex:316–317 · Severity: suggestion · Pattern: C
Now:
```tex
Darüber liegen zwei p-Orbitale senkrecht zur Achse, die mit Wasserstoffatomen auf der Achse nicht
überlappen können und daher nichtbindend und energiegleich sind.
```
Proposed:
```tex
Darüber liegen zwei p-Orbitale senkrecht zur Achse. Sie können mit Wasserstoffatomen auf der Achse nicht
überlappen und sind daher nichtbindend und energiegleich.
```
Reason: "die" stands right after "Achse" and is first read as referring to it.

**F26** · Where: ch20_01.tex:326–327 · Severity: suggestion · Pattern: B
Now:
```tex
markieren die gemessenen Winkel von Wasser,
  \SI{\val{s201-th-h2o-1}}{\degree}, und Schwefelwasserstoff, \SI{\val{s201-th-h2s-1}}{\degree}.}
```
Proposed:
```tex
markieren die gemessenen Winkel von Wasser
  (\SI{\val{s201-th-h2o-1}}{\degree}) und Schwefelwasserstoff (\SI{\val{s201-th-h2s-1}}{\degree}).}
```
Reason: comma appositions of values (§3c); in parentheses at the noun they read cleanly.

**F27** · Where: ch20_01.tex:342–344 · Severity: should-fix · Pattern: C
Now:
```tex
besetzt, und der Anstieg von $1\mathrm{b}_2$ beim
Abwinkeln, der größer ist als der leichte Abfall von $2\mathrm{a}_1$, legt nahe, dass ein solches
Molekül, etwa Berylliumhydrid, linear bleiben sollte.
```
Proposed:
```tex
besetzt. Beim
Abwinkeln steigt $1\mathrm{b}_2$ stärker an, als $2\mathrm{a}_1$ leicht abfällt; das legt nahe, dass ein solches
Molekül, etwa Berylliumhydrid, linear bleiben sollte.
```
Reason: a relative clause separates the nominal subject "der Anstieg" from its verb "legt nahe"; the comparison is the point.

**F28** · Where: ch20_01.tex:350–351 · Severity: suggestion · Pattern: B
Now:
```tex
und ist stärker gewinkelt, mit
\SI{\val{s201-th-h2s-1}}{\degree} nahe am linken Rand von Abbildung~\ref{fig-ch20-hyb-walsh}.
```
Proposed:
```tex
und ist stärker gewinkelt; sein Winkel von
\SI{\val{s201-th-h2s-1}}{\degree} liegt nahe am linken Rand von Abbildung~\ref{fig-ch20-hyb-walsh}.
```
Reason: the value trails as a "mit" tail after the predicate.

**F29** · Where: ch20_01.tex:353–355 · Severity: should-fix · Pattern: C
Now:
```tex
Das passt zu den fast reinen p-Hybridorbitalen der Bindungen,
die sein Winkel in Beispiel~\ref{ex-ch20-hyb-water} ergab, ist aber eine Faustregel und keine
Herleitung,
```
Proposed:
```tex
Das passt zu Beispiel~\ref{ex-ch20-hyb-water}, in dem sein Winkel fast reine p-Hybridorbitale
für die Bindungen ergab. Diese Erklärung ist aber eine Faustregel und keine
Herleitung,
```
Reason: "die" can point to "Hybridorbitalen" or "Bindungen" and be read as subject or object; "ist aber" then lacks a visible subject.

**F30** · Where: ch20_01.tex:363 · Severity: suggestion · Pattern: B
Now:
```tex
zwischen den beiden a-Orbitalen beim Abwinkeln, einer der beiden Effekte, die $3\mathrm{a}_1$ absenken.
```
Proposed:
```tex
zwischen den beiden a-Orbitalen beim Abwinkeln; sie ist einer der beiden Effekte, die $3\mathrm{a}_1$ absenken.
```
Reason: trailing apposition ", einer der beiden Effekte, die".

**F31** · Where: ch20_01.tex:367–368 · Severity: should-fix · Pattern: A
Now:
```tex
3s-Orbitals des Schwefels, und seine Bindungen sind nahezu reines p, während im delokalisierten Bild
sein 3s überwiegend im tiefsten Valenzorbital bleibt,
```
Proposed:
```tex
3s-Orbitals des Schwefels, und seine Bindungen sind nahezu reines p. Im delokalisierten Bild dagegen
bleibt sein 3s überwiegend im tiefsten Valenzorbital,
```
Reason: ", und …, während …, dem Gegenstück" makes a 50-word sentence; the contrast deserves its own sentence.

### ch20_01_practice.tex

**F32** · Where: ch20_01_practice.tex:22–23 · Severity: should-fix · Pattern: E
Now:
```tex
(Tabelle~\ref{tab-ch20-hyb-pes}), in Kilojoule pro Mol
an, und als Vielfaches der thermischen Energie $k_\mathrm{B}T$ bei \SI{\val{s201-T}}{\kelvin}.}
```
Proposed:
```tex
(Tabelle~\ref{tab-ch20-hyb-pes}) in Kilojoule pro Mol
und als Vielfaches der thermischen Energie $k_\mathrm{B}T$ bei \SI{\val{s201-T}}{\kelvin} an.}
```
Reason: the second requested unit trails after the verb particle "an".

**F33** · Where: ch20_01_practice.tex:30–32 · Severity: should-fix · Pattern: C
Now:
```tex
Ein Molekül AH$_2$ hat sechs Valenzelektronen, die in seiner
energetisch tiefsten Anordnung paarweise die drei tiefsten Orbitale aus
Abbildung~\ref{fig-ch20-hyb-walsh} besetzen.
```
Proposed:
```tex
Ein Molekül AH$_2$ hat sechs Valenzelektronen. In seiner
energetisch tiefsten Anordnung besetzen sie paarweise die drei tiefsten Orbitale aus
Abbildung~\ref{fig-ch20-hyb-walsh}.
```
Reason: "die … die drei tiefsten Orbitale besetzen": both nouns are plural, so "die" can be subject or object.

**F34** · Where: ch20_01_practice.tex:36 · Severity: suggestion · Pattern: B
Now:
```tex
$\varphi_b=-\sin\alpha\,\psi_1+\cos\alpha\,\psi_2$ ersetzt, mit einem beliebigen Winkel $\alpha$.
```
Proposed:
```tex
$\varphi_b=-\sin\alpha\,\psi_1+\cos\alpha\,\psi_2$ ersetzt; dabei ist $\alpha$ ein beliebiger Winkel.
```
Reason: the condition trails after the verb as a "mit" tail.

### ch20_01_solutions.tex

**F35** · Where: ch20_01_solutions.tex:4 · Severity: suggestion · Pattern: B
Now:
```tex
des ganzen Moleküls, mit einem eigenen Eigenwert, der Orbitalenergie.
```
Proposed:
```tex
des ganzen Moleküls und hat einen eigenen Eigenwert, die Orbitalenergie.
```
Reason: a "mit" tail plus apposition after the predicate.

**F36** · Where: ch20_01_solutions.tex:43–44 · Severity: suggestion · Pattern: B
Now:
```tex
der thermischen Energie bei Raumtemperatur, eine große Energie auf der
Skala der Moleküle.}
```
Proposed:
```tex
der thermischen Energie bei Raumtemperatur; auf der
Skala der Moleküle ist das eine große Energie.}
```
Reason: trailing apposition ", eine große Energie".

**F37** · Where: ch20_01_solutions.tex:71–72 · Severity: should-fix · Pattern: C
Now:
```tex
Die beiden Sätze unterscheiden sich nur im Vorzeichen
eines Orbitals, das weder sein Quadrat noch die Dichte ändert.}
```
Proposed:
```tex
Die beiden Sätze unterscheiden sich nur im Vorzeichen
eines Orbitals; dieser Vorzeichenwechsel ändert weder das Quadrat des Orbitals noch die Dichte.}
```
Reason: "das" can refer to "Vorzeichen" or "Orbital" (both neuter); the English means the sign.

**F38** · Where: ch20_01_solutions.tex:85–86 · Severity: should-fix · Pattern: A
Now:
```tex
Ein wahrscheinlicher Grund ist, dass das 2s-Orbital energetisch tiefer
liegt als die 2p-Orbitale, und ein Paar,
```
Proposed:
```tex
Ein wahrscheinlicher Grund: Das 2s-Orbital liegt energetisch tiefer
als die 2p-Orbitale, und ein Paar,
```
Reason: ", und ein Paar … gewinnt" breaks out of the "dass" clause into main-clause order; the colon makes both parts main clauses.

### ch20_02.tex

**F39** · Where: ch20_02.tex:12–13 · Severity: suggestion · Pattern: A
Now:
```tex
Doppelbindungen, und die Thermochemie konnte
nur sagen,
```
Proposed:
```tex
Doppelbindungen. Die Thermochemie konnte
nur sagen,
```
Reason: a second statement with its own subject chained to a long "dass" sentence.

**F40** · Where: ch20_02.tex:16–17 · Severity: should-fix · Pattern: B
Now:
```tex
veröffentlichte Erich Hückel eine quantentheoretische Behandlung des Benzols, den Ursprung des
Modells der $\pi$-Elektronen, das wir in diesem Abschnitt aufbauen und das seinen Namen trägt.
```
Proposed:
```tex
veröffentlichte Erich Hückel eine quantentheoretische Behandlung des Benzols. Aus ihr ging das
Modell der $\pi$-Elektronen hervor, das seinen Namen trägt und das wir in diesem Abschnitt aufbauen.
```
Reason: trailing apposition "den Ursprung des Modells" carrying two relative clauses.

**F41** · Where: ch20_02.tex:19 · Severity: suggestion · Pattern: B
Now:
```tex
und zwei Zahlen, das Coulomb-Integral
```
Proposed:
```tex
und zwei Zahlen: das Coulomb-Integral
```
Reason: the two numbers are named in an apposition list; a colon introduces them.

**F42** · Where: ch20_02.tex:23–24 · Severity: suggestion · Pattern: D
Now:
```tex
warum Ringe mit sechs $\pi$-Elektronen besonders sind und
ein Ring mit vier nicht, und es ordnet die Farben konjugierter Ketten.
```
Proposed:
```tex
warum Ringe mit sechs $\pi$-Elektronen eine Sonderstellung haben und
ein Ring mit vier nicht, und es bringt die Farben konjugierter Ketten in die richtige Reihenfolge.
```
Reason: "besonders sind" and "ordnet die Farben" render "are special" and "orders the colors".

**F43** · Where: ch20_02.tex:44 · Severity: should-fix · Pattern: C
Now:
```tex
Die Methode macht dann vier weitere Näherungen, die eine bessere Rechnung jeweils fallen lässt.
```
Proposed:
```tex
Die Methode führt dann vier weitere Näherungen ein; eine bessere Rechnung lässt jede von ihnen fallen.
```
Reason: "die eine bessere Rechnung" is first read as "die eine" (the one); "Näherungen machen" renders "make approximations".

**F44** · Where: ch20_02.tex:45–46 · Severity: suggestion · Pattern: B
Now:
```tex
dasselbe Coulomb-Integral $\alpha$, die Energie eines Elektrons
in einem 2p-Orbital innerhalb des Moleküls, gleich ob
```
Proposed:
```tex
dasselbe Coulomb-Integral $\alpha$ (die Energie eines Elektrons
in einem 2p-Orbital innerhalb des Moleküls), gleich ob
```
Reason: the apposition and the "gleich ob" clause run together; parentheses separate definition from condition.

**F45** · Where: ch20_02.tex:54–55 · Severity: suggestion · Pattern: B
Now:
```tex
brauchen wir meist nur den
Betrag des Resonanzintegrals, $|\beta|$.
```
Proposed:
```tex
brauchen wir meist nur den
Betrag $|\beta|$ des Resonanzintegrals.
```
Reason: §3c: the symbol names "den Betrag" and belongs right after it (OS's "dem Umfang 2πr eines Rings").

**F46** · Where: ch20_02.tex:96–97 · Severity: suggestion · Pattern: B
Now:
```tex
Ihre Lösungen sind die Eigenwerte $E$, die Orbitalenergien, und zu jedem von ihnen ein
\term{Eigenvektor} $\vect{c}$, die Spalte der Koeffizienten des betreffenden Molekülorbitals.
```
Proposed:
```tex
Ihre Lösungen sind die Eigenwerte $E$ (die Orbitalenergien) und zu jedem von ihnen ein
\term{Eigenvektor} $\vect{c}$, nämlich die Spalte der Koeffizienten des betreffenden Molekülorbitals.
```
Reason: two comma appositions in one list make "die Orbitalenergien" look like a third solution.

**F47** · Where: ch20_02.tex:101–102 · Severity: suggestion · Pattern: A
Now:
```tex
überall sonst Nullen hat, und erhalten
$(\vect{H}-E\mathbf{1})\vect{c}=0$, ein lineares
```
Proposed:
```tex
überall sonst Nullen hat. So erhalten wir
$(\vect{H}-E\mathbf{1})\vect{c}=0$, ein lineares
```
Reason: "wir schreiben …, wobei …, und erhalten" carries the subject across a "wobei" clause.

**F48** · Where: ch20_02.tex:114–116 · Severity: suggestion · Pattern: E
Now:
```tex
Die Rechnung wird daher einfacher in der reduzierten Energie
$x=(E-\alpha)/\beta$, mit $E=\alpha+x\beta$, sodass jeder Diagonaleintrag zu $(\alpha-E)/\beta=-x$
wird.
```
Proposed:
```tex
Einfacher wird die Rechnung daher in der reduzierten Energie
$x=(E-\alpha)/\beta$, also mit $E=\alpha+x\beta$; jeder Diagonaleintrag wird dann zu $(\alpha-E)/\beta=-x$.
```
Reason: "wird einfacher in …" is English order; the "mit"-formula and "sodass" then pile up after it.

**F49** · Where: ch20_02.tex:126–127 · Severity: suggestion · Pattern: E
Now:
```tex
Abschnitt~\ref{sec-ch19-lcao}, jetzt symmetrisch angeordnet, um $|\beta|$ unterhalb und oberhalb von
$\alpha$, weil die Überlappung weggefallen ist.
```
Proposed:
```tex
Abschnitt~\ref{sec-ch19-lcao}. Weil die Überlappung weggefallen ist, liegen sie jetzt symmetrisch, um $|\beta|$ unterhalb und oberhalb von
$\alpha$.
```
Reason: participle tail plus cause after a complete sentence.

**F50** · Where: ch20_02.tex:147–149 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Determinante wird nach ihrer ersten Zeile entwickelt, indem man jeden Eintrag mit der kleineren
Determinante multipliziert, die übrig bleibt, wenn man Zeile und Spalte dieses Eintrags streicht, und
die Produkte mit abwechselnden Vorzeichen, $+$, $-$, $+$, \ldots, addiert.
```
Proposed:
```tex
Um eine Determinante nach ihrer ersten Zeile zu entwickeln, multipliziert man jeden Eintrag mit der kleineren
Determinante, die übrig bleibt, wenn man Zeile und Spalte dieses Eintrags streicht. Die Produkte
addiert man dann mit abwechselnden Vorzeichen ($+$, $-$, $+$, \ldots).
```
Reason: the second step of the recipe ("und die Produkte … addiert") comes after a relative and a "wenn" clause inside "indem".

**F51** · Where: ch20_02.tex:163 · Severity: suggestion · Pattern: A
Now:
```tex
$x^2$, nämlich $(x^2)^2-3x^2+1=0$, und die Lösungsformel
```
Proposed:
```tex
$x^2$, nämlich $(x^2)^2-3x^2+1=0$. Die Lösungsformel
```
Reason: the solution step is chained to the observation with ", und".

**F52** · Where: ch20_02.tex:199–200 · Severity: suggestion · Pattern: B
Now:
```tex
in denen \texttt{M} für
$(\vect{H}-\alpha\mathbf{1})/\beta$ steht, die Matrix mit einer 1 für jedes gebundene Paar:
```
Proposed:
```tex
in denen \texttt{M} für die Matrix
$(\vect{H}-\alpha\mathbf{1})/\beta$ steht, mit einer 1 für jedes gebundene Paar:
```
Reason: the noun "die Matrix" belongs before its formula, not after the verb.

**F53** · Where: ch20_02.tex:226–227 · Severity: suggestion · Pattern: B
Now:
```tex
diesen
Betrag nennen wir die \term{Delokalisierungsenergie}, die Energie, die gewonnen wird,
```
Proposed:
```tex
diesen
Betrag nennen wir die \term{Delokalisierungsenergie}. Sie ist die Energie, die gewonnen wird,
```
Reason: "die Delokalisierungsenergie, die Energie, die" stacks three "die" in a row.

**F54** · Where: ch20_02.tex:229–230 · Severity: should-fix · Pattern: C
Now:
```tex
Sie stammt aus dem mittleren Glied zwischen den Atomen 2 und 3, das zwei getrennte
Doppelbindungen ohne $\pi$-Bindung lassen.
```
Proposed:
```tex
Sie stammt aus der mittleren Bindung zwischen den Atomen 2 und 3, die bei zwei getrennten
Doppelbindungen ohne $\pi$-Bindung bliebe.
```
Reason: "das zwei getrennte Doppelbindungen … lassen" reads first as "das" subject; "Glied" renders "link".

**F55** · Where: ch20_02.tex:239 · Severity: suggestion · Pattern: D
Now:
```tex
dieselbe Umgebung sieht
```
Proposed:
```tex
dieselbe Umgebung hat
```
Reason: "sieht dieselbe Umgebung" renders "sees the same environment".

**F56** · Where: ch20_02.tex:284–285 · Severity: should-fix · Pattern: C
Now:
```tex
er ist daher ein Parameter des Modells und kein Integral, das eine Rechnung
reproduzieren würde.
```
Proposed:
```tex
er ist daher ein Parameter des Modells und kein Integral, das sich mit einer Rechnung
reproduzieren ließe.
```
Reason: "das eine Rechnung reproduzieren würde" can mean the integral reproduces a calculation.

**F57** · Where: ch20_02.tex:299–300 · Severity: suggestion · Pattern: C
Now:
```tex
Die Bindungen, die die Thermochemie nur als weder einfach noch doppelt beschreiben konnte, sind in
diesem Bild sechs Bindungen, auf die sich drei $\pi$-Elektronenpaare verteilen.
```
Proposed:
```tex
Die Thermochemie konnte die Bindungen nur als weder einfach noch doppelt beschreiben; in
diesem Bild sind es sechs Bindungen, auf die sich drei $\pi$-Elektronenpaare verteilen.
```
Reason: "die die" with a 12-word relative clause before the verb (OS, P3).

**F58** · Where: ch20_02.tex:308–309 · Severity: suggestion · Pattern: A
Now:
```tex
beschreibt einen Zustand, nicht zwei Zustände, die zeitlich abwechseln, und die zusätzliche
Stabilität gehört zu diesem einen Zustand.
```
Proposed:
```tex
beschreibt einen Zustand, nicht zwei Zustände, die sich zeitlich abwechseln. Die zusätzliche
Stabilität gehört zu diesem einen Zustand.
```
Reason: ", und die zusätzliche" first reads as a third item; "abwechseln" needs "sich" for states taking turns.

**F59** · Where: ch20_02.tex:316–319 · Severity: suggestion · Pattern: B
Now:
```tex
Es gibt ein einzelnes
tiefstes Niveau, $m=0$, bei $\alpha+2\beta$; darüber folgen entartete Paare, $m=\pm1$, $\pm2$ und so
weiter; und ein Ring mit einer geraden Zahl von Kohlenstoffatomen endet mit einem einzelnen obersten
Niveau, $m=N/2$.
```
Proposed:
```tex
Es gibt ein einzelnes
tiefstes Niveau ($m=0$) bei $\alpha+2\beta$; darüber folgen entartete Paare ($m=\pm1$, $\pm2$ und so
weiter), und ein Ring mit einer geraden Zahl von Kohlenstoffatomen endet mit einem einzelnen obersten
Niveau ($m=N/2$).
```
Reason: three comma appositions of quantum numbers; in parentheses at the noun (§3c).

**F60** · Where: ch20_02.tex:321–323 · Severity: should-fix · Pattern: B
Now:
```tex
wenn er 2, 6, 10, \ldots{} $\pi$-Elektronen enthält, zwei mehr als ein Vielfaches von
vier, wie schon das Ringmodell aus Abschnitt~\ref{sec-ch16-ring} gezeigt hat
(\ref{chl-ch16-rin-fourn}).
```
Proposed:
```tex
wenn er 2, 6, 10, \ldots{} $\pi$-Elektronen enthält, also zwei mehr als ein Vielfaches von
vier. Das hat schon das Ringmodell aus Abschnitt~\ref{sec-ch16-ring} gezeigt
(\ref{chl-ch16-rin-fourn}).
```
Reason: the defining sentence of the 4n+2 rule ends in an apposition and a "wie schon" tail, 50 words long.

**F61** · Where: ch20_02.tex:325–327 · Severity: suggestion · Pattern: E
Now:
```tex
Benzol mit sechs Elektronen und einer $\pi$-Energie, die um
$\val{s202-bz-ht}|\beta|$ unter der des Hexatriens liegt (Tabelle~\ref{tab-ch20-huc-levels}), ist der
Standardfall.
```
Proposed:
```tex
Der Standardfall ist Benzol mit sechs Elektronen und einer $\pi$-Energie, die um
$\val{s202-bz-ht}|\beta|$ unter der des Hexatriens liegt (Tabelle~\ref{tab-ch20-huc-levels}).
```
Reason: the short predicate "ist der Standardfall" comes after a 20-word subject; known first, then the example.

**F62** · Where: ch20_02.tex:334–335 · Severity: suggestion · Pattern: B
Now:
```tex
(gepunktete Linie), mit den
  bindenden Niveaus darunter, sodass die Achse $-x$ aus Abbildung~\ref{fig-ch20-huc-det} zeigt;
```
Proposed:
```tex
(gepunktete Linie). Die
  bindenden Niveaus liegen unten, sodass die Achse $-x$ aus Abbildung~\ref{fig-ch20-huc-det} zeigt;
```
Reason: the caption piles "berechnet …, in Einheiten …, mit …, sodass" onto one noun phrase.

**F63** · Where: ch20_02.tex:352–353 · Severity: suggestion · Pattern: B
Now:
```tex
erhöht also die $\pi$-Energie, das
Gegenteil des Benzols.
```
Proposed:
```tex
erhöht also die $\pi$-Energie; beim
Benzol ist es umgekehrt.
```
Reason: trailing nominative apposition with no reference noun ("the opposite of benzene").

**F64** · Where: ch20_02.tex:387–388 · Severity: should-fix · Pattern: C
Now:
```tex
die kleinste Energie, die ein
$\pi$-Elektron in ein leeres Orbital heben kann.
```
Proposed:
```tex
also die kleinste Energie, mit der sich ein
$\pi$-Elektron in ein leeres Orbital heben lässt.
```
Reason: "die kleinste Energie, die ein π-Elektron … heben kann" can mean the electron lifts the energy.

**F65** · Where: ch20_02.tex:392–393 · Severity: suggestion · Pattern: E
Now:
```tex
schrumpft der Abstand mit
der Kettenlänge auf dieselbe Weise, wie zu erwarten, weil
```
Proposed:
```tex
schrumpft der Abstand erwartungsgemäß
auf dieselbe Weise mit der Kettenlänge, weil
```
Reason: "wie zu erwarten" inserted as an English comma aside between manner and cause.

**F66** · Where: ch20_02.tex:395–396 · Severity: suggestion · Pattern: D
Now:
```tex
also \val{s202-box4} für Butadien und \val{s202-box6} für Hexatrien, gegenüber den
Hückel-Verhältnissen \val{s202-rel4} und \val{s202-rel6}.
```
Proposed:
```tex
also \val{s202-box4} für Butadien und \val{s202-box6} für Hexatrien; die entsprechenden
Hückel-Verhältnisse betragen \val{s202-rel4} und \val{s202-rel6}.
```
Reason: the "gegenüber" tail renders "against"; the comparison needs its own verb.

**F67** · Where: ch20_02.tex:430–432 · Severity: suggestion · Pattern: F
Now:
```tex
Benzol ist farblos, und seine
schwächste Bande bei \SI{\val{s202-bz-lam}}{\nano\metre} in Cyclohexan liegt bei
\SI{\val{s202-bz-ev}}{\electronvolt},
```
Proposed:
```tex
Benzol ist farblos; seine
schwächste Bande (\SI{\val{s202-bz-lam}}{\nano\metre} in Cyclohexan) liegt bei
\SI{\val{s202-bz-ev}}{\electronvolt},
```
Reason: "Bande bei … liegt bei …" puts two values with "bei" side by side.

**F68** · Where: ch20_02.tex:441–443 · Severity: suggestion · Pattern: E
Now:
```tex
Ein Elektron in
ein leeres Orbital zu heben, ändert die Abstoßung zwischen den Elektronen viel stärker als der
Vergleich zweier Grundzustände, und
```
Proposed:
```tex
Hebt man ein Elektron in
ein leeres Orbital, so ändert sich die Abstoßung zwischen den Elektronen viel stärker als beim
Vergleich zweier Grundzustände, und
```
Reason: the infinitive subject and "als der Vergleich" make the comparison read as if the comparison changed the repulsion.

### ch20_02_practice.tex

**F69** · Where: ch20_02_practice.tex:13–15 · Severity: should-fix · Pattern: E
Now:
```tex
Vergleichen Sie jeden Wert mit
einer $\pi$-Bindung des Ethens plus, beim Radikal und beim Anion, einem oder zwei Elektronen in einem
nichtbindenden p-Orbital bei $\alpha$, und
```
Proposed:
```tex
Vergleichen Sie jeden Wert mit
einer $\pi$-Bindung des Ethens (beim Radikal und beim Anion zusätzlich mit einem oder zwei Elektronen in einem
nichtbindenden p-Orbital bei $\alpha$), und
```
Reason: "plus, beim Radikal und beim Anion, einem" interrupts an English "plus" construction; the reader loses the case.

**F70** · Where: ch20_02_practice.tex:26–27 · Severity: suggestion · Pattern: B
Now:
```tex
Cyclopentadienylanion, ein planarer Ring aus fünf Kohlenstoffatomen mit sechs $\pi$-Elektronen, der
in der Sandwichverbindung Ferrocen an Eisen bindet.
```
Proposed:
```tex
Cyclopentadienylanion. Dieser planare Ring aus fünf Kohlenstoffatomen mit sechs $\pi$-Elektronen bindet
in der Sandwichverbindung Ferrocen an Eisen.
```
Reason: trailing apposition with a relative clause after the verb.

**F71** · Where: ch20_02_practice.tex:42–44 · Severity: should-fix · Pattern: E
Now:
```tex
und beschreiben Sie, wie sich der relative
Abstand von Ethen bis Decapentaen ändert, mit Butadien und Hexatrien aus
Tabelle~\ref{tab-ch20-huc-levels}.}
```
Proposed:
```tex
und beschreiben Sie, wie sich der relative
Abstand von Ethen bis Decapentaen ändert; nehmen Sie dazu Butadien und Hexatrien aus
Tabelle~\ref{tab-ch20-huc-levels} hinzu.}
```
Reason: the dangling "mit Butadien und Hexatrien" tail cannot be attached to any verb.

**F72** · Where: ch20_02_practice.tex:48–49 · Severity: suggestion · Pattern: F
Now:
```tex
(b) Geben Sie für jede der drei Bindungen anhand der Vorzeichen
der Koeffizienten an den beiden Atomen an, ob
```
Proposed:
```tex
(b) Entscheiden Sie für jede der drei Bindungen anhand der Vorzeichen
der Koeffizienten an ihren beiden Atomen, ob
```
Reason: "an den beiden Atomen an" puts the preposition and the verb particle side by side.

**F73** · Where: ch20_02_practice.tex:54–56 · Severity: should-fix · Pattern: B
Now:
```tex
(a) Setzen Sie Koeffizienten an, die sich wie die Wellenfunktion
$\mathrm{e}^{\mathrm{i}m\varphi}$ des Teilchens auf einem Ring (Abschnitt~\ref{sec-ch16-ring}) um den
Ring wiederholen, $c_j=\mathrm{e}^{2\pi\mathrm{i}mj/N}$, und
```
Proposed:
```tex
(a) Setzen Sie Koeffizienten $c_j=\mathrm{e}^{2\pi\mathrm{i}mj/N}$ an, die sich wie die Wellenfunktion
$\mathrm{e}^{\mathrm{i}m\varphi}$ des Teilchens auf einem Ring (Abschnitt~\ref{sec-ch16-ring}) um den
Ring wiederholen, und
```
Reason: OS's P4 case: the formula names "Koeffizienten" and belongs at the noun, not after the relative clause.

### ch20_02_solutions.tex

**F74** · Where: ch20_02_solutions.tex:14–17 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Das Kation bringt zwei
Elektronen im tiefsten Niveau unter, $E_\pi=2\alpha+\val{s202-al-2x}\beta$. Das Radikal hat ein
zusätzliches Elektron bei $\alpha$, $E_\pi=3\alpha+\val{s202-al-2x}\beta$, das Anion zwei,
$E_\pi=4\alpha+\val{s202-al-2x}\beta$.
```
Proposed:
```tex
(b) Das Kation bringt zwei
Elektronen im tiefsten Niveau unter: $E_\pi=2\alpha+\val{s202-al-2x}\beta$. Das Radikal hat ein
zusätzliches Elektron bei $\alpha$ ($E_\pi=3\alpha+\val{s202-al-2x}\beta$), das Anion zwei
($E_\pi=4\alpha+\val{s202-al-2x}\beta$).
```
Reason: results in comma appositions after the verb; "bei α, E_π = …" reads as one expression.

**F75** · Where: ch20_02_solutions.tex:99 · Severity: suggestion · Pattern: B
Now:
```tex
\val{s202-box22}, ein Verhältnis von \val{s202-c22-ratio}, schon nahe am Grenzwert.}
```
Proposed:
```tex
\val{s202-box22}; ihr Verhältnis von \val{s202-c22-ratio} liegt schon nahe am Grenzwert.}
```
Reason: verbless trailing apposition carrying the conclusion.

### ch20_03.tex

**F76** · Where: ch20_03.tex:21–22 · Severity: should-fix · Pattern: C
Now:
```tex
Die Abstoßung durch einen Mittelwert zu ersetzen, ist die erste Entscheidung, die eine solche Rechnung
trifft, und eine zweite kommt hinzu, denn
```
Proposed:
```tex
Die Abstoßung durch einen Mittelwert zu ersetzen, ist die erste Entscheidung einer solchen
Rechnung. Eine zweite kommt hinzu, denn
```
Reason: "die eine solche Rechnung" is first read as "die eine"; the ", und … denn …, dessen" chain runs to 45 words.

**F77** · Where: ch20_03.tex:27–28 · Severity: suggestion · Pattern: B
Now:
```tex
in der richtigen Reihenfolge wieder, jede um
\val{s203-ex-errmin}--\val{s203-ex-errmax}~eV zu hoch.
```
Proposed:
```tex
in der richtigen Reihenfolge wieder; jede liegt um
\val{s203-ex-errmin}--\val{s203-ex-errmax}~eV zu hoch.
```
Reason: verbless tail after the separable verb.

**F78** · Where: ch20_03.tex:35 · Severity: suggestion · Pattern: A
Now:
```tex
von beiden Orten zugleich, und sie verhindert, dass
```
Proposed:
```tex
von beiden Orten zugleich. Sie verhindert, dass
```
Reason: cause and consequence of the repulsion in one 45-word ", und" sentence.

**F79** · Where: ch20_03.tex:39–40 · Severity: suggestion · Pattern: F
Now:
```tex
Der Ansatz besteht darin, die Abstoßung, die ein Elektron in jedem Augenblick von den anderen
erfährt, durch die Abstoßung durch deren mittlere Verteilung zu ersetzen.
```
Proposed:
```tex
Der Ansatz ersetzt die Abstoßung, die ein Elektron in jedem Augenblick von den anderen
erfährt, durch die Abstoßung, die von deren mittlerer Verteilung ausgeht.
```
Reason: "durch die Abstoßung durch" repeats the preposition in two senses.

**F80** · Where: ch20_03.tex:43–44 · Severity: suggestion · Pattern: B
Now:
```tex
in einem festen Potential,
der Anziehung durch die Kerne plus der Abstoßung durch die Wolken aller anderen Elektronen;
```
Proposed:
```tex
in einem festen Potential
aus der Anziehung durch die Kerne und der Abstoßung durch die Wolken aller anderen Elektronen;
```
Reason: dative apposition with "plus" renders the English; "aus … und" states what the potential consists of.

**F81** · Where: ch20_03.tex:59–60 · Severity: suggestion · Pattern: C
Now:
```tex
Ihr Operator enthält die Orbitale, die die Gleichung erst liefern
soll,
```
Proposed:
```tex
Ihr Operator enthält die Orbitale, die sich erst aus der Gleichung ergeben
sollen,
```
Reason: "die die Gleichung … soll": the reader decides subject and object only at the verb.

**F82** · Where: ch20_03.tex:69 · Severity: suggestion · Pattern: G
Now:
```tex
Die Lösung von Gl.~\ref{eq-ch20-har-hf} in diesem Feld ergibt neue Orbitale,
```
Proposed:
```tex
Lösen wir Gl.~\ref{eq-ch20-har-hf} in diesem Feld, so erhalten wir neue Orbitale,
```
Reason: the neighboring sentences say "wir beginnen", "wir bauen auf"; the nominal subject breaks that line.

**F83** · Where: ch20_03.tex:70–71 · Severity: should-fix · Pattern: C
Now:
```tex
so reproduziert das Feld,
das sie erzeugen, sie selbst.
```
Proposed:
```tex
so liefert das Feld,
das sie erzeugen, wieder dieselben Orbitale.
```
Reason: "das sie erzeugen, sie selbst" stacks three pronouns; "sie selbst" reads as "they themselves".

**F84** · Where: ch20_03.tex:77–78 · Severity: should-fix · Pattern: E
Now:
```tex
das Ergebnis als nächste Schätzung verwenden und das wiederholen, $x_{n+1}=g(x_n)$,
wobei $n$ die Schritte zählt, bis die Änderung
```
Proposed:
```tex
das Ergebnis als nächste Schätzung verwenden und das wiederholen ($x_{n+1}=g(x_n)$,
wobei $n$ die Schritte zählt), bis die Änderung
```
Reason: the "bis" clause belongs to "wiederholen" but follows the formula and the "wobei" clause; it reads as part of the counting.

**F85** · Where: ch20_03.tex:88–90 · Severity: suggestion · Pattern: E
Now:
```tex
Wir bauen es
als Linearkombination $\psi_1=c_1\chi_1+c_2\chi_2+\cdots+c_N\chi_N$ aus
Abschnitt~\ref{sec-ch19-lcao} auf,
```
Proposed:
```tex
Wir bauen es
wie in Abschnitt~\ref{sec-ch19-lcao} als Linearkombination $\psi_1=c_1\chi_1+c_2\chi_2+\cdots+c_N\chi_N$
auf,
```
Reason: "… aus Abschnitt 19.4 auf" reads as "built from Section 19.4"; the source belongs in front.

**F86** · Where: ch20_03.tex:102–105 · Severity: should-fix · Pattern: E
Now:
```tex
Energien solcher Rechnungen werden in Hartree angegeben,
$E_\mathrm{h}=e^2/(4\pi\varepsilon_0a_0)$ (Abschnitt~\ref{sec-ch17-hydrogen}), wobei
$1\ E_\mathrm{h}$ gleich \val{s203-EheV}~eV ist, oder \SI{\val{s203-EhkJ}}{\kilo\joule\per\mole} für
ein Hartree pro Molekül.
```
Proposed:
```tex
Energien solcher Rechnungen werden in Hartree angegeben
($E_\mathrm{h}=e^2/(4\pi\varepsilon_0a_0)$, Abschnitt~\ref{sec-ch17-hydrogen}). Dabei ist
$1\ E_\mathrm{h}$ gleich \val{s203-EheV}~eV; ein Hartree pro Molekül entspricht
\SI{\val{s203-EhkJ}}{\kilo\joule\per\mole}.
```
Reason: ", oder … für ein Hartree pro Molekül" trails after the closed "wobei" clause.

**F87** · Where: ch20_03.tex:119–120 · Severity: suggestion · Pattern: B
Now:
```tex
wird sein Fehler in jeder Runde ungefähr mit $-\val{s203-it-gp}$
multipliziert, der Steigung $g'$ aus dem Mathe-Hinweis.
```
Proposed:
```tex
wird sein Fehler in jeder Runde ungefähr mit $-\val{s203-it-gp}$
multipliziert; das ist die Steigung $g'$ aus dem Mathe-Hinweis.
```
Reason: dative apposition after the verb, far from the value it names.

**F88** · Where: ch20_03.tex:124–125 · Severity: suggestion · Pattern: F
Now:
```tex
schrumpft um denselben Faktor und liegt auf einer logarithmischen Achse nahezu auf einer
Geraden,
```
Proposed:
```tex
schrumpft um denselben Faktor; auf einer logarithmischen Achse ergibt er nahezu eine
Gerade,
```
Reason: "liegt auf einer … Achse … auf einer Geraden" repeats "auf" in two senses.

**F89** · Where: ch20_03.tex:137–139 · Severity: should-fix · Pattern: C
Now:
```tex
Toleranz von
  $10^{-\val{s203-it-tol-exp}}\ E_\mathrm{h}$, die die Änderung in Runde \val{s203-it-nstop} erstmals
  unterschreitet;
```
Proposed:
```tex
Toleranz von
  $10^{-\val{s203-it-tol-exp}}\ E_\mathrm{h}$; in Runde \val{s203-it-nstop} fällt die Änderung erstmals
  darunter;
```
Reason: "die die Änderung … unterschreitet": both nouns are feminine singular, so it can mean the tolerance undercuts the change.

**F90** · Where: ch20_03.tex:181–182 · Severity: should-fix · Pattern: B
Now:
```tex
mit $\zeta$ in Einheiten von $a_0^{-2}$, die Glockenform des Grundzustands des Oszillators
(Abschnitt~\ref{sec-ch15-oscillator}), in drei Dimensionen gedreht.
```
Proposed:
```tex
mit $\zeta$ in Einheiten von $a_0^{-2}$. Das ist die Glockenform des Grundzustands des Oszillators
(Abschnitt~\ref{sec-ch15-oscillator}), in drei Dimensionen gedreht.
```
Reason: the apposition follows "Einheiten von a₀⁻²" and first reads as describing the units.

**F91** · Where: ch20_03.tex:203–204 · Severity: suggestion · Pattern: E
Now:
```tex
und ihre Integrale müssen numerisch
ausgewertet werden, mit weit höherem Aufwand.
```
Proposed:
```tex
und ihre Integrale müssen mit weit höherem Aufwand
numerisch ausgewertet werden.
```
Reason: the cost trails after the verb as an English afterthought.

**F92** · Where: ch20_03.tex:214–215 · Severity: suggestion · Pattern: B
Now:
```tex
„\engl{Slater-type orbital from three Gaussians}“, ein Slater-Orbital aus
drei Gauß-Funktionen.
```
Proposed:
```tex
„\engl{Slater-type orbital from three Gaussians}“ (ein Slater-Orbital aus
drei Gauß-Funktionen).
```
Reason: the gloss after the quote reads as a further apposition to "STO-3G"; parentheses mark it as translation.

**F93** · Where: ch20_03.tex:249–250 · Severity: suggestion · Pattern: B
Now:
```tex
einen Satz von d-Funktionen hinzu, nach einer Konvention dieses Satzes sechs
statt fünf; das ergibt
```
Proposed:
```tex
einen Satz von d-Funktionen hinzu (nach einer Konvention dieses Satzes sechs
statt fünf); das ergibt
```
Reason: verbless tail after the verb particle "hinzu".

**F94** · Where: ch20_03.tex:259–260 · Severity: suggestion · Pattern: B
Now:
```tex
eine Schale von Polarisationsfunktionen hinzu, am
Sauerstoff d, dann f, dann g, sodass
```
Proposed:
```tex
eine Schale von Polarisationsfunktionen hinzu (am
Sauerstoff d, dann f, dann g), sodass
```
Reason: as F93.

**F95** · Where: ch20_03.tex:295–297 · Severity: suggestion · Pattern: D
Now:
```tex
Der Schritt zu $\mathord{\text{6-31G*}}$ nimmt weitere
\val{s203-w-d-631s}~m$E_\mathrm{h}$ weg, doch der größte Teil davon, \val{s203-w-d-sv}~m$E_\mathrm{h}$,
stammt
```
Proposed:
```tex
Der Schritt zu $\mathord{\text{6-31G*}}$ senkt sie um weitere
\val{s203-w-d-631s}~m$E_\mathrm{h}$, doch der größte Teil davon (\val{s203-w-d-sv}~m$E_\mathrm{h}$)
stammt
```
Reason: "nimmt … weg" renders "takes off"; the value in commas sits between subject and verb.

**F96** · Where: ch20_03.tex:304–307 · Severity: should-fix · Pattern: C
Now:
```tex
Eine
vollständige Basis kann jedes Orbital bilden, das eine endliche bilden kann; daher fällt kein Satz
unter das \term{Hartree-Fock-Limit}, die Energie, die eine vollständige Basis ergäbe, und die Reihe
nähert sich ihm.
```
Proposed:
```tex
Eine
vollständige Basis kann jedes Orbital bilden, das sich mit einer endlichen Basis bilden lässt. Daher fällt kein Satz
unter das \term{Hartree-Fock-Limit}, also unter die Energie, die sich mit einer vollständigen Basis ergäbe, und die Reihe
nähert sich diesem Limit.
```
Reason: "das eine endliche" and "die eine vollständige Basis" both read first as "das eine/die eine"; the definition is a trailing apposition.

**F97** · Where: ch20_03.tex:319–320 · Severity: should-fix · Pattern: D
Now:
```tex
und die Zeile $\mathord{\text{cc-pVTZ}}$
stammt aus genau der folgenden:\par
```
Proposed:
```tex
und die Tabellenzeile $\mathord{\text{cc-pVTZ}}$
stammt aus genau der folgenden Datei:\par
```
Reason: next to a text file, "die Zeile cc-pVTZ" reads as a line of that file; the English means the table row.

**F98** · Where: ch20_03.tex:348–350 · Severity: should-fix · Pattern: C
Now:
```tex
Als \texttt{water\_hf.in} gespeichert und mit dem Befehl
\texttt{psi4 -n 2 water\_hf.in} gestartet, wobei \texttt{-n 2} Psi4 zwei Prozessorkerne nutzen lässt,
liefert die Datei eine Energie, die gerundet $E_\mathrm{HF}=\val{s203-w-E-tz}\ E_\mathrm{h}$ beträgt.
```
Proposed:
```tex
Speichert man die Datei als \texttt{water\_hf.in} und startet sie mit dem Befehl
\texttt{psi4 -n 2 water\_hf.in} (\texttt{-n 2} lässt Psi4 zwei Prozessorkerne nutzen), so liefert
sie eine Energie, die gerundet $E_\mathrm{HF}=\val{s203-w-E-tz}\ E_\mathrm{h}$ beträgt.
```
Reason: a 30-word participle opening with a "wobei" clause inside it before the subject appears.

**F99** · Where: ch20_03.tex:391–392 · Severity: suggestion · Pattern: E
Now:
```tex
Die Reihenfolge der vier Banden stimmt, und jede Vorhersage ist zu hoch, um
\val{s203-ex-err-1b1}, \val{s203-ex-err-3a1}, \val{s203-ex-err-1b2} und \val{s203-ex-err-2a1}~eV.
```
Proposed:
```tex
Die Reihenfolge der vier Banden stimmt; die Vorhersagen liegen um
\val{s203-ex-err-1b1}, \val{s203-ex-err-3a1}, \val{s203-ex-err-1b2} und \val{s203-ex-err-2a1}~eV zu hoch.
```
Reason: "ist zu hoch, um …" first reads as "too high to"; the amounts belong before "zu hoch".

**F100** · Where: ch20_03.tex:397–399 · Severity: should-fix · Pattern: C
Now:
```tex
Das mittlere Feld erfasst
außerdem die Energie nicht, die Elektronen gewinnen, indem sie einander in jedem Augenblick
ausweichen.
```
Proposed:
```tex
Das mittlere Feld erfasst
außerdem nicht, wie viel Energie Elektronen gewinnen, indem sie einander in jedem Augenblick
ausweichen.
```
Reason: "die Energie nicht, die Elektronen gewinnen" reads first as "the electrons win".

**F101** · Where: ch20_03.tex:411–414 · Severity: should-fix · Pattern: E
Now:
```tex
Die HOMO-Spalte von Tabelle~\ref{tab-ch20-har-ladder} zeigt zusammen mit vier weiteren Basissätzen,
die die CCCBDB vergleicht ($\mathord{\text{6-31G}}$, $\mathord{\text{6-311G**}}$,
$\mathord{\text{aug-cc-pVDZ}}$ und $\mathord{\text{aug-cc-pVTZ}}$), dass dieser Fehler nicht von der
Basis stammt.
```
Proposed:
```tex
Die HOMO-Spalte von Tabelle~\ref{tab-ch20-har-ladder} und vier weitere Basissätze aus dem Vergleich
der CCCBDB ($\mathord{\text{6-31G}}$, $\mathord{\text{6-311G**}}$,
$\mathord{\text{aug-cc-pVDZ}}$ und $\mathord{\text{aug-cc-pVTZ}}$) zeigen, dass dieser Fehler nicht von der
Basis stammt.
```
Reason: "zeigt … dass" is split by a "die die" relative clause and a list in parentheses.

**F102** · Where: ch20_03.tex:414–415 · Severity: suggestion · Pattern: B
Now:
```tex
steigt von \val{s203-k-sto}~eV mit $\mathord{\text{STO-3G}}$,
unterhalb der gemessenen \val{s203-w-IEexp}~eV, auf
```
Proposed:
```tex
steigt von \val{s203-k-sto}~eV mit $\mathord{\text{STO-3G}}$
(unterhalb der gemessenen \val{s203-w-IEexp}~eV) auf
```
Reason: the comma aside splits "von … auf"; parentheses keep the pair together.

**F103** · Where: ch20_03.tex:419–420 · Severity: should-fix · Pattern: C
Now:
```tex
ändert den Wert nur um etwa \val{s203-k-last}~meV, und er kommt
\val{s203-k-gap-aqz}~eV über dem Experiment zur Ruhe.
```
Proposed:
```tex
ändert den Wert nur um etwa \val{s203-k-last}~meV; der Wert kommt
\val{s203-k-gap-aqz}~eV über dem Experiment zur Ruhe.
```
Reason: "er" points first to the subject "der letzte Schritt", not to "den Wert".

**F104** · Where: ch20_03.tex:430–431 · Severity: should-fix · Pattern: B
Now:
```tex
und seine Abstoßung durch das andere Elektron,
$J=\val{s203-mc-J}\ E_\mathrm{h}$.
```
Proposed:
```tex
und seine Abstoßung
$J=\val{s203-mc-J}\ E_\mathrm{h}$ durch das andere Elektron.
```
Reason: §3c: J names the repulsion, not the electron it now follows.

**F105** · Where: ch20_03.tex:438–439 · Severity: suggestion · Pattern: B
Now:
```tex
ist eine solche Summe, ein
weiterer Grund, warum sein $\beta$ ein angepasster Parameter und keine berechnete Energie ist.
```
Proposed:
```tex
ist eine solche Summe; auch
deshalb ist sein $\beta$ ein angepasster Parameter und keine berechnete Energie.
```
Reason: trailing apposition ", ein weiterer Grund, warum".

**F106** · Where: ch20_03.tex:447–448 · Severity: suggestion · Pattern: B
Now:
```tex
Ihr
Ergebnis mit \val{s203-he-Nbestw} Funktionen, $\val{s203-he-E8}\ E_\mathrm{h}$, liegt
```
Proposed:
```tex
Ihr
Ergebnis von $\val{s203-he-E8}\ E_\mathrm{h}$ mit \val{s203-he-Nbestw} Funktionen liegt
```
Reason: a value in commas between subject and verb.

**F107** · Where: ch20_03.tex:450–451 · Severity: suggestion · Pattern: D
Now:
```tex
das Negative der
Summe seiner beiden Ionisierungsenergien
```
Proposed:
```tex
die negative
Summe seiner beiden Ionisierungsenergien
```
Reason: "das Negative" renders "the negative of"; in German it means "the bad side".

### ch20_03_practice.tex

**F108** · Where: ch20_03_practice.tex:11–12 · Severity: suggestion · Pattern: B
Now:
```tex
lösen, mit Aktivitätskoeffizienten gleich 1 und
Konzentrationen in Einheiten von $c^\circ$.
```
Proposed:
```tex
lösen; dabei sind die Aktivitätskoeffizienten gleich 1 und die
Konzentrationen in Einheiten von $c^\circ$ angegeben.
```
Reason: the assumptions trail after the verb as a "mit" tail.

**F109** · Where: ch20_03_practice.tex:55 · Severity: suggestion · Pattern: B
Now:
```tex
Exponenten mit dem besten für Wasserstoff, $8/(9\pi)$, und mit
```
Proposed:
```tex
Exponenten mit dem besten Wert $8/(9\pi)$ für Wasserstoff und mit
```
Reason: comma apposition of a formula after an elliptic "dem besten".

**F110** · Where: ch20_03_practice.tex:58–59 · Severity: suggestion · Pattern: B
Now:
```tex
Vergleichen Sie $E$ mit der gemessenen Energie des Heliums,
$\val{s203-he-Emeas}\ E_\mathrm{h}$, und
```
Proposed:
```tex
Vergleichen Sie $E$ mit der gemessenen Energie
$\val{s203-he-Emeas}\ E_\mathrm{h}$ des Heliums, und
```
Reason: §3c: the value names "der gemessenen Energie".

**F111** · Where: ch20_03_practice.tex:69 · Severity: suggestion · Pattern: B
Now:
```tex
gemessenen Energie, $\val{s203-he-Emeas}\ E_\mathrm{h}$, und
```
Proposed:
```tex
gemessenen Energie von $\val{s203-he-Emeas}\ E_\mathrm{h}$, und
```
Reason: as F110.

### ch20_03_solutions.tex

**F112** · Where: ch20_03_solutions.tex:17–18 · Severity: suggestion · Pattern: D
Now:
```tex
, gegenüber \val{s203-p1-pH1} allein aus
dem ersten Schritt.
```
Proposed:
```tex
; der erste Schritt allein
ergäbe \val{s203-p1-pH1}.
```
Reason: the "gegenüber" tail renders "against"; the comparison needs a verb.

**F113** · Where: ch20_03_solutions.tex:56–58 · Severity: suggestion · Pattern: E
Now:
```tex
Die drei äußeren Banden fallen jetzt zu
niedrig aus, um \val{s203-p5-err-1b1}, \val{s203-p5-err-3a1} und \val{s203-p5-err-1b2}~eV, die Bande
$2\mathrm{a}_1$ um \val{s203-p5-err-2a1}~eV zu hoch.
```
Proposed:
```tex
Die drei äußeren Banden fallen jetzt um
\val{s203-p5-err-1b1}, \val{s203-p5-err-3a1} und \val{s203-p5-err-1b2}~eV zu niedrig aus, die Bande
$2\mathrm{a}_1$ um \val{s203-p5-err-2a1}~eV zu hoch.
```
Reason: the amounts trail after "zu niedrig aus"; the second half already has the German order.

**F114** · Where: ch20_03_solutions.tex:61–62 · Severity: suggestion · Pattern: B
Now:
```tex
ist die von $\mathord{\text{3-21G}}$ mit \val{s203-k-321}~eV,
wo sich die beiden Fehler weitgehend aufheben, eine Fehlerkompensation und keine Verbesserung.}
```
Proposed:
```tex
ist die von $\mathord{\text{3-21G}}$ mit \val{s203-k-321}~eV.
Dort heben sich die beiden Fehler weitgehend auf; das ist eine Fehlerkompensation und keine Verbesserung.}
```
Reason: "wo …" plus a verbless apposition carry the conclusion after the sentence is complete.

**F115** · Where: ch20_03_solutions.tex:64–65 · Severity: should-fix · Pattern: B
Now:
```tex
nennt die letzte $\val{s203-p6-E-tz}\ E_\mathrm{h}$, die Energie bei der
optimierten Struktur, gerundet die $\val{s203-w-E-tz}\ E_\mathrm{h}$ der Tabelle.
```
Proposed:
```tex
nennt die letzte die Energie bei der
optimierten Struktur: $\val{s203-p6-E-tz}\ E_\mathrm{h}$, gerundet die $\val{s203-w-E-tz}\ E_\mathrm{h}$ der Tabelle.
```
Reason: value, apposition and a second value with "gerundet" in one comma chain; the reader cannot tell which is the object.

**F116** · Where: ch20_03_solutions.tex:87 · Severity: suggestion · Pattern: B
Now:
```tex
Der Exponent ist größer als der des Wasserstoffs, \val{s203-c1-zH}, weil
```
Proposed:
```tex
Der Exponent ist größer als der Wert \val{s203-c1-zH} für Wasserstoff, weil
```
Reason: comma apposition of a value; the next clause already says "der Wert … für He⁺".

**F117** · Where: ch20_03_solutions.tex:118–119 · Severity: suggestion · Pattern: B
Now:
```tex
$-K_\mathrm{a}c/(K_\mathrm{a}+x)^2=-x/(K_\mathrm{a}+x)$, im Betrag kleiner als 1 für jedes positive
$x$, hier $-\val{s203-c3-slopeb}$.
```
Proposed:
```tex
$-K_\mathrm{a}c/(K_\mathrm{a}+x)^2=-x/(K_\mathrm{a}+x)$; ihr Betrag ist für jedes positive
$x$ kleiner als 1, hier beträgt sie $-\val{s203-c3-slopeb}$.
```
Reason: two verbless tails after the formula.

### ch20_04.tex

**F118** · Where: ch20_04.tex:6–7 · Severity: suggestion · Pattern: B
Now:
```tex
gewinnen die Energie zurück, die dem mittleren
Feld fehlt, zu Kosten, die steil steigen, und eine berechnete Zahl
```
Proposed:
```tex
gewinnen zu steil steigenden Kosten die Energie zurück, die dem mittleren
Feld fehlt; eine berechnete Zahl
```
Reason: "zu Kosten, die …" trails after the relative clause, and ", und" joins an unrelated statement.

**F119** · Where: ch20_04.tex:9–11 · Severity: should-fix · Pattern: E
Now:
```tex
Für ein Wassermolekül beträgt die Energie, die die Hartree-Fock-Methode auslässt, das Gegenstück zu
der Lücke, die Abschnitt~\ref{sec-ch20-hartreefock} für Helium gefunden hat, mindestens
$\val{s204-lead-ec}\ E_\mathrm{h}$, nur
```
Proposed:
```tex
Die Hartree-Fock-Methode lässt für ein Wassermolekül eine Energie aus, die das Gegenstück zu
der Lücke ist, die Abschnitt~\ref{sec-ch20-hartreefock} für Helium gefunden hat. Diese Energie beträgt mindestens
$\val{s204-lead-ec}\ E_\mathrm{h}$, nur
```
Reason: "beträgt" waits 25 words, through a "die die" clause and an apposition, for its value.

**F120** · Where: ch20_04.tex:13–15 · Severity: should-fix · Pattern: B
Now:
```tex
oder \val{s204-lead-ratio}\,\% der
\SI{\val{s204-at-h2o}}{\kilo\joule\per\mole}, die nötig sind, um ein Mol Wassermoleküle in Atome zu
zerlegen, der Atomisierungsenthalpie aus Abschnitt~\ref{sec-ch03-formation}.
```
Proposed:
```tex
oder \val{s204-lead-ratio}\,\% der
Atomisierungsenthalpie aus Abschnitt~\ref{sec-ch03-formation}, also der \SI{\val{s204-at-h2o}}{\kilo\joule\per\mole}, die nötig sind, um ein Mol Wassermoleküle in Atome zu
zerlegen.
```
Reason: the genitive apposition "der Atomisierungsenthalpie" comes after the infinitive clause and reads as a new object.

**F121** · Where: ch20_04.tex:20–22 · Severity: suggestion · Pattern: B
Now:
```tex
Wellenfunktionsmethoden fügen sie schrittweise hinzu, zu Kosten, die mit
der Größe des Moleküls steil steigen, während Dichtefunktionale den größten Teil davon mit einer
Näherungsformel weit billiger erreichen.
```
Proposed:
```tex
Wellenfunktionsmethoden fügen sie schrittweise hinzu, wobei die Kosten mit
der Größe des Moleküls steil steigen. Dichtefunktionale erreichen den größten Teil davon mit einer
Näherungsformel weit billiger.
```
Reason: "zu Kosten, die" trails after the verb particle, and the contrast is buried in a "während" clause.

**F122** · Where: ch20_04.tex:24–25 · Severity: suggestion · Pattern: A
Now:
```tex
gemessenen
Spektrum, und mit dem frei verfügbaren Programm
```
Proposed:
```tex
gemessenen
Spektrum. Mit dem frei verfügbaren Programm
```
Reason: the practical pointer to Psi4 is chained to the principle with ", und".

**F123** · Where: ch20_04.tex:30–31 · Severity: suggestion · Pattern: E
Now:
```tex
Das mittlere Feld lässt jedes Elektron sich in der gemittelten Ladungswolke aller anderen bewegen und
erfasst daher nicht,
```
Proposed:
```tex
Im mittleren Feld bewegt sich jedes Elektron in der gemittelten Ladungswolke aller anderen. Dieses Bild
erfasst daher nicht,
```
Reason: "lässt jedes Elektron sich … bewegen" is a stiff causative rendering of "lets each electron move".

**F124** · Where: ch20_04.tex:54–55 · Severity: suggestion · Pattern: F
Now:
```tex
Rechnungen aus der CCCBDB aus
Abschnitt~\ref{sec-ch20-hartreefock} ergeben
```
Proposed:
```tex
Rechnungen aus der CCCBDB
(Abschnitt~\ref{sec-ch20-hartreefock}) ergeben
```
Reason: "aus der CCCBDB aus Abschnitt" repeats "aus" in two senses.

**F125** · Where: ch20_04.tex:60–61 · Severity: should-fix · Pattern: B
Now:
```tex
unkorreliert lassen, eine verbreitete Einsparung, die
Frozen-Core-Näherung (Näherung des eingefrorenen Rumpfes) heißt.
```
Proposed:
```tex
unkorreliert lassen. Diese verbreitete Einsparung heißt
Frozen-Core-Näherung (Näherung des eingefrorenen Rumpfes).
```
Reason: ", eine verbreitete Einsparung, die" is the role file's trailing apposition, here closing a 45-word sentence.

**F126** · Where: ch20_04.tex:65–66 · Severity: should-fix · Pattern: B
Now:
```tex
ergeben die \term{Atomisierungsenergie} $D_\mathrm{e}$, die Energie,
die nötig ist,
```
Proposed:
```tex
ergeben die \term{Atomisierungsenergie} $D_\mathrm{e}$. Das ist die Energie,
die nötig ist,
```
Reason: after a 20-word subject the definition follows as a second apposition with a participle tail; 50 words in all.

**F127** · Where: ch20_04.tex:78 · Severity: suggestion · Pattern: A
Now:
```tex
Der Anteil, der die Bindung erreicht, ist groß, und der wahrscheinliche Grund ist, dass die Bindungen
```
Proposed:
```tex
Der Anteil, der die Bindung erreicht, ist groß. Der wahrscheinliche Grund ist, dass die Bindungen
```
Reason: observation and explanation in one ", und" sentence.

**F128** · Where: ch20_04.tex:89–90 · Severity: suggestion · Pattern: D
Now:
```tex
Bis zur zweiten Ordnung im Sinne von
Abschnitt~\ref{sec-ch18-approx} geführt, ergibt sie die Methode, die MP2 heißt.
```
Proposed:
```tex
Führt man die Störungstheorie wie in
Abschnitt~\ref{sec-ch18-approx} bis zur zweiten Ordnung, so ergibt sich die Methode, die MP2 heißt.
```
Reason: "im Sinne von" is a listed calque, and "sie" after the fronted participle points to "die Störung" rather than the theory.

**F129** · Where: ch20_04.tex:94–95 · Severity: suggestion · Pattern: B
Now:
```tex
in jeder Kombination in
leere Orbitale übergehen, die Einfach- und Doppelanregungen.
```
Proposed:
```tex
in jeder Kombination in
leere Orbitale übergehen; das sind die Einfach- und Doppelanregungen.
```
Reason: trailing apposition after the verb; it reads as renaming "leere Orbitale".

**F130** · Where: ch20_04.tex:126–128 · Severity: should-fix · Pattern: B
Now:
```tex
fügen
$\val{s204-trip-mEh}\ \mathrm{m}E_\mathrm{h}$ hinzu, etwa \SI{\val{s204-trip-kj}}{\kilo\joule\per\mole},
wenig gegenüber der Gesamtenergie, aber nicht gegenüber einer Reaktionsenergie.
```
Proposed:
```tex
fügen
$\val{s204-trip-mEh}\ \mathrm{m}E_\mathrm{h}$ hinzu, etwa \SI{\val{s204-trip-kj}}{\kilo\joule\per\mole}.
Das ist wenig gegenüber der Gesamtenergie, aber nicht gegenüber einer Reaktionsenergie.
```
Reason: the judgment, the point of the sentence, is a verbless tail after two values.

**F131** · Where: ch20_04.tex:132 · Severity: suggestion · Pattern: D
Now:
```tex
Die Basis zählt ebenso viel wie die Methode, am meisten für die Korrelationsenergie.
```
Proposed:
```tex
Die Basis ist ebenso wichtig wie die Methode, vor allem für die Korrelationsenergie.
```
Reason: "zählt ebenso viel" and "am meisten für" render "matters as much" and "most of all for".

**F132** · Where: ch20_04.tex:138–139 · Severity: suggestion · Pattern: D
Now:
```tex
Jede berechnete Zahl
trägt daher zwei Angaben, die Methode und die Basis, zusammen geschrieben wie
```
Proposed:
```tex
Zu jeder berechneten Zahl
gehören daher zwei Angaben, die Methode und die Basis, zusammengeschrieben wie
```
Reason: "trägt zwei Angaben" renders "carries two labels"; "zusammengeschrieben" is one word in this sense.

**F133** · Where: ch20_04.tex:153–154 · Severity: suggestion · Pattern: E
Now:
```tex
In der Praxis löst die Methode Orbitalgleichungen ganz ähnlich den Hartree-Fock-Gleichungen, in der
Form, die Kohn und Sham \val{s204-ks-year} veröffentlicht haben.
```
Proposed:
```tex
In der Praxis löst die Methode Orbitalgleichungen, die den Hartree-Fock-Gleichungen ganz ähnlich sind,
und zwar in der Form, die Kohn und Sham \val{s204-ks-year} veröffentlicht haben.
```
Reason: the postposed adjective phrase "ganz ähnlich den …" and the "in der Form" tail follow English order.

**F134** · Where: ch20_04.tex:157–158 · Severity: should-fix · Pattern: B
Now:
```tex
wobei die eckigen Klammern ein Funktional kennzeichnen, eine Zahl,
die aus einer ganzen Funktion berechnet wird.
```
Proposed:
```tex
wobei die eckigen Klammern ein Funktional kennzeichnen. Ein Funktional ist eine Zahl,
die aus einer ganzen Funktion berechnet wird.
```
Reason: "eine Zahl" after "kennzeichnen" reads as a second object of the brackets.

**F135** · Where: ch20_04.tex:159–161 · Severity: should-fix · Pattern: C
Now:
```tex
Die Näherung in unseren Tabellen ist B3LYP, die einen
Anteil Hartree-Fock-Austausch mit Termen mischt, die aus der Dichte gebildet sind und daraus, wie
steil sie sich von Punkt zu Punkt ändert.
```
Proposed:
```tex
Die Näherung in unseren Tabellen ist B3LYP. Sie mischt einen
Anteil Hartree-Fock-Austausch mit Termen, die aus der Dichte gebildet sind und daraus, wie
steil sich die Dichte von Punkt zu Punkt ändert.
```
Reason: two nested relative clauses and a final "sie" that can point to the approximation or the density.

**F136** · Where: ch20_04.tex:170 · Severity: suggestion · Pattern: C
Now:
```tex
$-\val{s204-t1-ccsdt-e}\ E_\mathrm{h}$, und sie liegt in jeder Basis der CCCBDB unter CCSD(T).
```
Proposed:
```tex
$-\val{s204-t1-ccsdt-e}\ E_\mathrm{h}$. Die B3LYP-Energie liegt in jeder Basis der CCCBDB unter CCSD(T).
```
Reason: "sie" follows "der CCSD(T)-Energie" and can point to it instead of the B3LYP energy.

**F137** · Where: ch20_04.tex:170–172 · Severity: should-fix · Pattern: C
Now:
```tex
Ein Teil
der Lücke ist die Korrelation der beiden 1s-Elektronen des Sauerstoffs, die die CCSD(T)-Energie mit
eingefrorenem Rumpf auslässt.
```
Proposed:
```tex
Ein Teil
der Lücke ist die Korrelation der beiden 1s-Elektronen des Sauerstoffs; die CCSD(T)-Energie mit
eingefrorenem Rumpf lässt diese Korrelation aus.
```
Reason: "die die CCSD(T)-Energie … auslässt": "die" can point to the correlation or the electrons and be subject or object.

**F138** · Where: ch20_04.tex:186–188 · Severity: should-fix · Pattern: C
Now:
```tex
fester Kerne, einem
Punkt der Potentialfläche aus Abschnitt~\ref{sec-ch11-collisions}, die die Born-Oppenheimer-Näherung
aus Abschnitt~\ref{sec-ch19-pairbond} definiert.
```
Proposed:
```tex
fester Kerne, also zu einem
Punkt der Potentialfläche aus Abschnitt~\ref{sec-ch11-collisions}. Diese Fläche ist durch die Born-Oppenheimer-Näherung
aus Abschnitt~\ref{sec-ch19-pairbond} definiert.
```
Reason: "die die Born-Oppenheimer-Näherung … definiert": both nouns feminine singular, so the surface can seem to define the approximation.

**F139** · Where: ch20_04.tex:227–228 · Severity: suggestion · Pattern: B
Now:
```tex
Gleichgewichtswerte sind, aus Spektren für den Boden
der Mulde abgeleitet.
```
Proposed:
```tex
Gleichgewichtswerte sind, die aus Spektren für den Boden
der Mulde abgeleitet wurden.
```
Reason: trailing participle phrase after the "weil" clause.

**F140** · Where: ch20_04.tex:237–240 · Severity: suggestion · Pattern: E
Now:
```tex
Wir nummerieren
sie in der Reihenfolge der Spektroskopiker, $\tilde{\nu}_1$ für die symmetrische Valenzschwingung,
$\tilde{\nu}_2$ für die Deformationsschwingung und $\tilde{\nu}_3$ für die antisymmetrische
Valenzschwingung, und geben sie als Wellenzahlen an.
```
Proposed:
```tex
Wir nummerieren
sie in der Reihenfolge der Spektroskopiker und geben sie als Wellenzahlen an: $\tilde{\nu}_1$ für die symmetrische Valenzschwingung,
$\tilde{\nu}_2$ für die Deformationsschwingung und $\tilde{\nu}_3$ für die antisymmetrische
Valenzschwingung.
```
Reason: "und geben sie … an" comes after a three-item list that is an apposition to "Reihenfolge".

**F141** · Where: ch20_04.tex:273–274 · Severity: suggestion · Pattern: B
Now:
```tex
und die skalierten Wellenzahlen, \val{s204-sc-b3-1}, \val{s204-sc-b3-2}
und \SI{\val{s204-sc-b3-3}}{\per\centi\metre}, liegen
```
Proposed:
```tex
und die skalierten Wellenzahlen (\val{s204-sc-b3-1}, \val{s204-sc-b3-2}
und \SI{\val{s204-sc-b3-3}}{\per\centi\metre}) liegen
```
Reason: three values in commas between subject and verb.

**F142** · Where: ch20_04.tex:275–276 · Severity: suggestion · Pattern: B
Now:
```tex
Der Faktor fasst
zwei verschiedene Dinge in einer Zahl zusammen, die Anharmonizität
```
Proposed:
```tex
Der Faktor fasst
zwei verschiedene Dinge in einer Zahl zusammen: die Anharmonizität
```
Reason: the two things are listed after the verb particle; a colon introduces them.

**F143** · Where: ch20_04.tex:283–284 · Severity: should-fix · Pattern: C
Now:
```tex
sind Grundschwingungen, die Übergänge vom
tiefsten zum nächsten Schwingungsniveau
```
Proposed:
```tex
sind Grundschwingungen, also Übergänge vom
tiefsten zum nächsten Schwingungsniveau
```
Reason: ", die Übergänge" is first read as a relative clause ("which transitions …") and the sentence derails.

**F144** · Where: ch20_04.tex:303–304 · Severity: suggestion · Pattern: B
Now:
```tex
minus der des Moleküls,
$\Delta_\mathrm{at}H^\circ=H(\mathrm{O})+2H(\mathrm{H})-H(\mathrm{H_2O})$, und jede Enthalpie ist eine
```
Proposed:
```tex
minus der des Moleküls
($\Delta_\mathrm{at}H^\circ=H(\mathrm{O})+2H(\mathrm{H})-H(\mathrm{H_2O})$). Jede Enthalpie ist eine
```
Reason: the defining formula trails in commas and then ", und" starts a new statement.

**F145** · Where: ch20_04.tex:311–312 · Severity: should-fix · Pattern: A
Now:
```tex
In der Differenz ergeben die elektronischen Energien $D_\mathrm{e}$,
die Korrektur des Moleküls wird abgezogen,
```
Proposed:
```tex
In der Differenz ergeben die elektronischen Energien $D_\mathrm{e}$.
Die Korrektur des Moleküls wird abgezogen,
```
Reason: comma splice; "D_e, die Korrektur des Moleküls" reads as an apposition until "wird abgezogen".

**F146** · Where: ch20_04.tex:326–327 · Severity: should-fix · Pattern: C
Now:
```tex
\val{s204-dhat-cc-errpct}\,\% unter den gemessenen \SI{\val{s204-at-h2o}}{\kilo\joule\per\mole}, eine
Lücke, die die unvollständige Basis zumindest zum Teil erklärt.
```
Proposed:
```tex
\val{s204-dhat-cc-errpct}\,\% unter den gemessenen \SI{\val{s204-at-h2o}}{\kilo\joule\per\mole}. Diese
Lücke erklärt sich zumindest zum Teil durch die unvollständige Basis.
```
Reason: "eine Lücke, die die unvollständige Basis … erklärt": both feminine singular, so the gap can seem to explain the basis.

**F147** · Where: ch20_04.tex:329–330 · Severity: suggestion · Pattern: B
Now:
```tex
Während Hartree-Fock nur \SI{\val{s204-dhat-hf}}{\kilo\joule\per\mole} erreicht,
\val{s204-dhat-hf-pct}\,\% des gemessenen Werts, ergibt
```
Proposed:
```tex
Während Hartree-Fock nur \SI{\val{s204-dhat-hf}}{\kilo\joule\per\mole} erreicht
(\val{s204-dhat-hf-pct}\,\% des gemessenen Werts), ergibt
```
Reason: the apposition between the "während" clause and the main verb reads as the subject of "ergibt".

**F148** · Where: ch20_04.tex:333–334 · Severity: suggestion · Pattern: C
Now:
```tex
Wahrscheinlich überschätzt sie die Bindung, während die unvollständige Basis sie unterschätzt, und die
beiden Fehler
```
Proposed:
```tex
Wahrscheinlich überschätzt MP2 die Bindung, während die unvollständige Basis sie unterschätzt, und die
beiden Fehler
```
Reason: two "sie" with different referents (the rung MP2, the binding) in one clause.

**F149** · Where: ch20_04.tex:334–336 · Severity: should-fix · Pattern: E
Now:
```tex
Jede Reaktionsenergie wird auf dieselbe Weise berechnet, als
Differenz von Gesamtenergien auf einem Theorieniveau, sodass sich Fehler teilweise aufheben, und dann
mit den Reaktionsenthalpien aus Abschnitt~\ref{sec-ch03-formation} verglichen.
```
Proposed:
```tex
Jede Reaktionsenergie wird auf dieselbe Weise berechnet, als
Differenz von Gesamtenergien auf einem Theorieniveau, sodass sich Fehler teilweise aufheben. Anschließend
wird sie mit den Reaktionsenthalpien aus Abschnitt~\ref{sec-ch03-formation} verglichen.
```
Reason: "und dann … verglichen" picks up "wird" across an apposition and a "sodass" clause.

**F150** · Where: ch20_04.tex:341–343 · Severity: should-fix · Pattern: B
Now:
```tex
gelten für Single-Point-Energien von
Methanol, also jeweils eine Energie bei einer festen Struktur, in sechs Basissätzen, alle mit einem
Programm auf einer Workstation IBM RS6000 aus den späten 1990er Jahren gerechnet.
```
Proposed:
```tex
gelten für Single-Point-Energien von
Methanol (jeweils eine Energie bei einer festen Struktur) in sechs Basissätzen. Alle wurden mit einem
Programm auf einer Workstation IBM RS6000 aus den späten 1990er Jahren gerechnet.
```
Reason: apposition, "in sechs Basissätzen" and a participle tail stack after the verb.

**F151** · Where: ch20_04.tex:345–346 · Severity: suggestion · Pattern: F
Now:
```tex
Auf logarithmischen Achsen wären Kosten, die mit einer Potenz der Zahl $N$ der Basisfunktionen
wachsen, eine Gerade, deren Steigung angäbe, wie steil die Kosten wachsen.
```
Proposed:
```tex
Kosten, die mit einer Potenz der Zahl $N$ der Basisfunktionen
wachsen, ergäben auf logarithmischen Achsen eine Gerade, deren Steigung angäbe, wie steil sie steigen.
```
Reason: "Kosten … wären eine Gerade" equates costs with a line; "wachsen … wachsen" repeats.

**F152** · Where: ch20_04.tex:354–356 · Severity: suggestion · Pattern: B
Now:
```tex
so gilt
$\log t=\log(\text{Konstante})+b\log N$, eine Gerade mit der Steigung $b$ auf logarithmischen Achsen,
so wie
```
Proposed:
```tex
so gilt
$\log t=\log(\text{Konstante})+b\log N$. Auf logarithmischen Achsen ist das eine Gerade mit der Steigung $b$,
so wie
```
Reason: the apposition "eine Gerade" and the "so wie" comparison trail after a formula that closes the sentence.

**F153** · Where: ch20_04.tex:366–369 · Severity: should-fix · Pattern: A
Now:
```tex
Die gemessenen Kurven sind jedoch gekrümmt statt gerade, und die von Hartree-Fock, B3LYP und
MP2 steigen über die vier kleinsten Basissätze sanft an und am steilsten zwischen \val{s204-n-adz} und
\val{s204-n1} Funktionen, wo die Hartree-Fock-Zeit auf das \val{s204-hf-jump}-Fache wächst, von
\SI{\val{s204-tm-hf-adz}}{\second} auf \SI{\val{s204-tm-hf-t1}}{\second}.
```
Proposed:
```tex
Die gemessenen Kurven sind jedoch gekrümmt statt gerade. Die von Hartree-Fock, B3LYP und
MP2 steigen über die vier kleinsten Basissätze sanft an und am steilsten zwischen \val{s204-n-adz} und
\val{s204-n1} Funktionen; dort wächst die Hartree-Fock-Zeit von
\SI{\val{s204-tm-hf-adz}}{\second} auf \SI{\val{s204-tm-hf-t1}}{\second}, also auf das \val{s204-hf-jump}-Fache.
```
Reason: 50 words with ", und", "wo" and a "von … auf" tail after the verb.

**F154** · Where: ch20_04.tex:416–417 · Severity: suggestion · Pattern: B
Now:
```tex
wächst die Zeit um den Faktor $2^{b}$, mit der zwischen den beiden größten
Basissätzen gemessenen Steigung $b$.
```
Proposed:
```tex
wächst die Zeit um den Faktor $2^{b}$; dabei ist $b$ die zwischen den beiden größten
Basissätzen gemessene Steigung.
```
Reason: the definition of b trails as a "mit" tail.

**F155** · Where: ch20_04.tex:463–466 · Severity: suggestion · Pattern: B
Now:
```tex
Legen Sie eine Umgebung an, einen eigenen Ordner von Programmen, den conda verwaltet, indem Sie
  den Befehl\\
  {\footnotesize\texttt{conda create -n p4dev psi4 python=3.12 -c conda-forge}}\\
  in einer Zeile eingeben und die Rückfrage mit \texttt{y} beantworten.
```
Proposed:
```tex
Legen Sie eine Umgebung an, also einen eigenen Ordner von Programmen, den conda verwaltet. Geben Sie dazu
  den Befehl\\
  {\footnotesize\texttt{conda create -n p4dev psi4 python=3.12 -c conda-forge}}\\
  in einer Zeile ein, und beantworten Sie die Rückfrage mit \texttt{y}.
```
Reason: apposition, relative clause and an "indem" clause around a displayed command; an instruction reads better as two steps.

**F156** · Where: ch20_04.tex:555–557 · Severity: suggestion · Pattern: D
Now:
```tex
wie in
  Tabelle~\ref{tab-ch20-cor-run}, wo die Bindung \SI{\val{s204-run-r}}{\pico\metre} lang ist, gegenüber
  gemessenen \SI{\val{s204-exp-r}}{\pico\metre}.
```
Proposed:
```tex
wie in
  Tabelle~\ref{tab-ch20-cor-run}: Dort ist die Bindung \SI{\val{s204-run-r}}{\pico\metre} lang, gemessen
  sind \SI{\val{s204-exp-r}}{\pico\metre}.
```
Reason: the "gegenüber" tail renders "against"; the comparison needs its own clause.

**F157** · Where: ch20_04.tex:561–562 · Severity: suggestion · Pattern: C
Now:
```tex
Diese kleinen Unterschiede stammen vor allem von der Konvergenztoleranz der Optimierung, die
  anhält, sobald die Kräfte klein und nicht erst null sind, und
```
Proposed:
```tex
Diese kleinen Unterschiede stammen vor allem von der Konvergenztoleranz (die Optimierung hält
  an, sobald die Kräfte klein und nicht erst null sind) und
```
Reason: "die" can point to "Konvergenztoleranz" or "Optimierung"; only the optimization stops.

### ch20_04_practice.tex

**F158** · Where: ch20_04_practice.tex:12–16 · Severity: should-fix · Pattern: E
Now:
```tex
Für Wasser gibt die CCCBDB mit HF eine Bindungslänge von
\SI{\val{s204-g-hf-6-31gs-r}}{\pico\metre} und einen Winkel von \SI{\val{s204-g-hf-6-31gs-th}}{\degree}
an, mit B3LYP \SI{\val{s204-g-b3lyp-6-31gs-r}}{\pico\metre} und
\SI{\val{s204-g-b3lyp-6-31gs-th}}{\degree} und mit MP2 \SI{\val{s204-g-mp2-6-31gs-r}}{\pico\metre} und
\SI{\val{s204-g-mp2-6-31gs-th}}{\degree}.
```
Proposed:
```tex
Für Wasser gibt die CCCBDB folgende Bindungslängen und Winkel an: mit HF
\SI{\val{s204-g-hf-6-31gs-r}}{\pico\metre} und \SI{\val{s204-g-hf-6-31gs-th}}{\degree},
mit B3LYP \SI{\val{s204-g-b3lyp-6-31gs-r}}{\pico\metre} und
\SI{\val{s204-g-b3lyp-6-31gs-th}}{\degree} und mit MP2 \SI{\val{s204-g-mp2-6-31gs-r}}{\pico\metre} und
\SI{\val{s204-g-mp2-6-31gs-th}}{\degree}.
```
Reason: two of three data pairs trail after the verb particle "an" without a verb.

**F159** · Where: ch20_04_practice.tex:46–47 · Severity: suggestion · Pattern: B
Now:
```tex
hinzu, $4RT$ für das Molekül und $\tfrac{5}{2}RT$ für jedes freie Atom,
bestimmen Sie
```
Proposed:
```tex
hinzu ($4RT$ für das Molekül und $\tfrac{5}{2}RT$ für jedes freie Atom),
bestimmen Sie
```
Reason: the apposition after "hinzu" reads as the start of the next instruction.

**F160** · Where: ch20_04_practice.tex:49–51 · Severity: should-fix · Pattern: E
Now:
```tex
Führen Sie die Geometrieoptimierung und die Frequenzrechnung aus
Abschnitt~\ref{sec-ch20-correlation} für Wasser mit Psi4 durch, nach den Installationsschritten dieses
Abschnitts, oder mit dem Programm, das Ihr Kurs verwendet, auf demselben Theorieniveau.
```
Proposed:
```tex
Führen Sie die Geometrieoptimierung und die Frequenzrechnung aus
Abschnitt~\ref{sec-ch20-correlation} für Wasser auf demselben Theorieniveau durch, entweder mit Psi4 nach den Installationsschritten dieses
Abschnitts oder mit dem Programm, das Ihr Kurs verwendet.
```
Reason: the alternative and the level of theory trail after "durch" in three comma tails.

**F161** · Where: ch20_04_practice.tex:67–73 · Severity: should-fix · Pattern: E
Now:
```tex
Begründen
Sie mit Tabelle~\ref{tab-ch20-cor-geometry} für die Fehler und mit den Zeiten für Methanol in der Basis
$\mathord{\text{cc-pVTZ}}$ auf derselben Workstation wie in Abbildung~\ref{fig-ch20-cor-cost}
(\SI{\val{s204-c2-tb3}}{\second} für B3LYP, \SI{\val{s204-c2-tmp2}}{\second} für MP2 und
\SI{\val{s204-c2-tcc}}{\second} für CCSD(T)), welches Theorieniveau die beste Genauigkeit pro
Kosteneinheit liefert, und geben Sie an, was Ihr Argument aus einem einzigen Molekül nicht ablesen
kann.}
```
Proposed:
```tex
Begründen
Sie, welches Theorieniveau die beste Genauigkeit pro Kosteneinheit liefert. Verwenden Sie dazu
Tabelle~\ref{tab-ch20-cor-geometry} für die Fehler und die Zeiten für Methanol in der Basis
$\mathord{\text{cc-pVTZ}}$ auf derselben Workstation wie in Abbildung~\ref{fig-ch20-cor-cost}
(\SI{\val{s204-c2-tb3}}{\second} für B3LYP, \SI{\val{s204-c2-tmp2}}{\second} für MP2 und
\SI{\val{s204-c2-tcc}}{\second} für CCSD(T)). Geben Sie auch an, was Ihr Argument aus einem einzigen Molekül nicht ablesen
kann.}
```
Reason: the question ("welches Theorieniveau") arrives after 40 words of sources; the task should come first.

### ch20_04_solutions.tex

**F162** · Where: ch20_04_solutions.tex:24–26 · Severity: suggestion · Pattern: C
Now:
```tex
aber nur, weil der Fehler
der kleinen Basis den Fehler des mittleren Feldes teilweise ausgleicht, den keine größere Basis
beseitigt.
```
Proposed:
```tex
aber nur, weil der Fehler
der kleinen Basis den Fehler des mittleren Feldes teilweise ausgleicht; diesen beseitigt keine größere Basis.
```
Reason: "den" after "ausgleicht" can point to either "Fehler".

**F163** · Where: ch20_04_solutions.tex:98–104 · Severity: should-fix · Pattern: E
Now:
```tex
Auf demselben Niveau deutet eine Bindungslänge, die um mehr als etwa
\SI{\val{s204-p6-tol-r}}{\pico\metre} von \SI{\val{s204-run-r}}{\pico\metre} abweicht, ein Winkel, der
um mehr als etwa \SI{\val{s204-p6-tol-th}}{\degree} von \SI{\val{s204-run-th}}{\degree} abweicht, oder
eine Wellenzahl, die um mehr als etwa \val{s204-p6-tol-nu}\,\% von der des Buchs abweicht (für die
Deformationsschwingung außerhalb von \val{s204-p6-nu2-lo} bis
\SI{\val{s204-p6-nu2-hi}}{\per\centi\metre}), auf einen Fehler hin, etwa eine andere Methode oder
Basis, eine unvollendete Optimierung oder einen Tippfehler in der Struktur.
```
Proposed:
```tex
Auf demselben Niveau deuten folgende Abweichungen auf einen Fehler hin: eine Bindungslänge, die um mehr als etwa
\SI{\val{s204-p6-tol-r}}{\pico\metre} von \SI{\val{s204-run-r}}{\pico\metre} abweicht, ein Winkel, der
um mehr als etwa \SI{\val{s204-p6-tol-th}}{\degree} von \SI{\val{s204-run-th}}{\degree} abweicht, oder
eine Wellenzahl, die um mehr als etwa \val{s204-p6-tol-nu}\,\% von der des Buchs abweicht (für die
Deformationsschwingung außerhalb von \val{s204-p6-nu2-lo} bis
\SI{\val{s204-p6-nu2-hi}}{\per\centi\metre}). Ursache kann etwa eine andere Methode oder
Basis sein, eine unvollendete Optimierung oder ein Tippfehler in der Struktur.
```
Reason: "deutet … auf einen Fehler hin" brackets 55 words and three relative clauses.

**F164** · Where: ch20_04_solutions.tex:130 · Severity: suggestion · Pattern: B
Now:
```tex
B3LYP kostet außerdem am wenigsten, \SI{\val{s204-c2-tb3}}{\second} gegenüber
```
Proposed:
```tex
B3LYP kostet außerdem am wenigsten: \SI{\val{s204-c2-tb3}}{\second} gegenüber
```
Reason: the evidence follows as a comma apposition; a colon marks it as such.

**F165** · Where: ch20_04_solutions.tex:150–151 · Severity: should-fix · Pattern: B
Now:
```tex
(c) Die Abschätzung übertrifft den Wert für $\mathord{\text{aug-cc-pVQZ}}$,
$-\val{s204-c3-aqz}\ \mathrm{m}E_\mathrm{h}$, dem Betrag nach, wie sie es sollte,
```
Proposed:
```tex
(c) Dem Betrag nach übertrifft die Abschätzung den Wert
$-\val{s204-c3-aqz}\ \mathrm{m}E_\mathrm{h}$ für $\mathord{\text{aug-cc-pVQZ}}$, wie sie es sollte,
```
Reason: the value in commas and the late "dem Betrag nach" leave the reader unsure what is compared; §3c.

**F166** · Where: ch20_04_solutions.tex:152–153 · Severity: suggestion · Pattern: C
Now:
```tex
Sie lässt weiterhin die Korrelation der beiden
1s-Elektronen des Sauerstoffs aus, die die Frozen-Core-Rechnungen weglassen, und alles,
```
Proposed:
```tex
Sie lässt weiterhin aus, was die Frozen-Core-Rechnungen weglassen (die Korrelation der beiden
1s-Elektronen des Sauerstoffs), und alles,
```
Reason: "die die Frozen-Core-Rechnungen weglassen": "die" can point to the electrons and be read as subject.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 6 | 10 | 16 |
| B trailing appositions, formulas or values misplaced (§3c) | 14 | 55 | 69 |
| C nested relatives, ambiguous pronouns, participle chains | 23 | 10 | 33 |
| D calques | 1 | 12 | 13 |
| E English information order | 13 | 13 | 26 |
| F same stem or word twice | 0 | 8 | 8 |
| G nominal style | 0 | 1 | 1 |
| **Total** | **57** | **109** | **166** |

Paragraphs: 231 units (prose blocks of the four sections and the opener, captions, boxes, and each practice item and
solution counted once; verbatim listings excluded; counted by script). 53 contain at least one should-fix:
**22.9 %**. With suggestions, 121 units (52.4 %) carry a flag.

Script check: every **Now** occurs exactly once in its file, every Where gives the lines the Now spans, every `\val`,
`\SI`, `\ref`, `\term`, `\engl` and `\texttt` of the Now is kept in the Proposed, and no digit is added or dropped
(the only new digits are in the names "B3LYP" in F136 and "MP2" in F148).

Not flagged on purpose: "kommt … zur Ruhe" for a converging iteration (five places in 20.3 and 20.4; a clear image,
though "konvergiert" would be plainer), "als Einzelheit der Messung abzutun" (20.1), short "die die" relatives that
read normally, the terse nominal steps of the solutions ("Ausmultiplizieren … ergibt"), the 1990er/RS6000 and
Psi4 details, locked terms, the "wir"/"Sie" register, and sentences I would merely phrase differently.

## Verdict

Chapter 20 is correct, terminologically clean German. To a German professor it reads like a careful translation
in about one paragraph in four, somewhat more often than Chapter 10. The most serious fault here is the relative
pronoun that can be read two ways ("die die …", "das eine …", "die eine …", a "die" after a feminine noun that
could be subject or object): pattern C holds 23 of the 57 should-fix flags. Trailing appositions of values and
formulas (§3c) are the most frequent pattern, but mostly suggestions. The stiffness clusters in the method prose
of 20.3 and 20.4 and in the long practice statements; the Hückel determinants, the hybrid-angle derivation and the
Psi4 walkthrough read naturally.

## For OS

None. Every proposed rewrite was checked against `book/src/ch20_*.tex`; each keeps all statements, conditions,
signs and numbers. Connectives added for clarity that the English carries by word order: "auch" (F2, F161), "also"
(F5, F22, F60, F64, F120, F138, F143, F153), "dagegen" (F6, F31), "dazu" (F71, F161), "Anschließend" (F149).
F54 calls the C2–C3 "link" "Bindung"; the English "middle link, between carbons 2 and 3" means that bond.
