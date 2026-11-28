# Fluency flags, Chapter 4 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `translations/de/agents/checker_fluency_de.md`, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/checks/ch10/fluency_sample_os.md`,
  `translations/de/spec/termbase_de_book.md` (sections A, B (Chapters 0–5), G, H, I), CLAUDE.md rules 1–3
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch04_opener.tex`,
  `ch04_01.tex` … `ch04_04.tex`, `ch04_01_practice.tex` … `ch04_04_practice.tex`, `ch04_01_solutions.tex` …
  `ch04_04_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are code blocks; line breaks inside them are the file's own line breaks, so each
  **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`, `\term`
  and all math are kept; no number is typed.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains, and pronouns that can point to two nouns or be read as
  subject or object; (D) calques; (E) English information order; (F) the same stem or word twice; (G) nominal style.
- Pronoun rule (role 0.2): every proposal was checked so that no relative or personal pronoun can point to two nouns
  or be read as either subject or object.

## Flags

### ch04_opener.tex

**F1** · Where: ch04_opener.tex:6 · Severity: suggestion · Pattern: A
Now:
```tex
Grenze, und die Kohlekraftwerke der USA wandelten 2025
```
Proposed:
```tex
Grenze: Die Kohlekraftwerke der USA wandelten 2025
```
Reason: the coal-plant figure illustrates the limit; ", und" attaches it as an unrelated second fact.

### ch04_01.tex

**F2** · Where: ch04_01.tex:14 · Severity: should-fix · Pattern: B
Now:
```tex
führt zur Entropie, einer Zustandsfunktion, die misst, auf wie viele Arten
```
Proposed:
```tex
führt zur Entropie. Diese Zustandsfunktion misst, auf wie viele Arten
```
Reason: the definition hangs on the noun as a ", einer …, die" apposition (P3); German states it in its own sentence.

**F3** · Where: ch04_01.tex:16–17 · Severity: suggestion · Pattern: E
Now:
```tex
Jede spontane Zustandsänderung, vom Gas, das ein Vakuum füllt, bis zur Wärme, die eine Tasse Kaffee
verlässt, erhöht die Gesamtentropie des Systems und seiner Umgebung.
```
Proposed:
```tex
Ob ein Gas ein Vakuum füllt oder Wärme eine Tasse Kaffee verlässt: Jede spontane
Zustandsänderung erhöht die Gesamtentropie des Systems und seiner Umgebung.
```
Reason: two relative clauses (15 words) separate subject and verb; the examples read better in front.

**F4** · Where: ch04_01.tex:45 · Severity: suggestion · Pattern: B
Now:
```tex
tatsächlich exotherm, darunter die Verbrennung von Methan, viele aber nicht.
```
Proposed:
```tex
tatsächlich exotherm, zum Beispiel die Verbrennung von Methan; viele andere sind es nicht.
```
Reason: after the inserted example the elliptic tail "viele aber nicht" reads like a fragment.

**F5** · Where: ch04_01.tex:56–58 · Severity: should-fix · Pattern: C
Now:
```tex
Gas, das das doppelte Volumen füllt, Tinte, die sich im Wasser verteilt, und Energie, die von heißem
Kaffee in einen Raum fließt, streben alle einem Zustand zu, der sich auf mehr Arten verwirklichen
lässt als der Zustand, den sie verlassen haben.
```
Proposed:
```tex
Gas füllt das doppelte Volumen, Tinte verteilt sich im Wasser, Energie fließt von heißem Kaffee in
einen Raum: Jedes Mal führt der Vorgang in einen Zustand, der sich auf mehr Arten verwirklichen
lässt als der Ausgangszustand.
```
Reason: "das das", three relative clauses before the verb and two more after it; the preceding "Ein" stays and starts
the new sentence.

**F6** · Where: ch04_01.tex:63–65 · Severity: should-fix · Pattern: C
Now:
```tex
Betrachten wir einen Kasten, den eine gedachte Ebene in zwei gleiche Hälften teilt und der vier
Moleküle eines idealen Gases enthält; wir bezeichnen sie mit A, B, C und D, um sie verfolgen zu
können.
```
Proposed:
```tex
Betrachten wir einen Kasten mit vier Molekülen eines idealen Gases, den eine gedachte Ebene in zwei
gleiche Hälften teilt. Um die Moleküle verfolgen zu können, bezeichnen wir sie mit A, B, C und D.
```
Reason: "den … und der" in two cases, and "sie" can point to the halves or to the molecules.

**F7** · Where: ch04_01.tex:68–70 · Severity: should-fix · Pattern: E
Now:
```tex
Eine gröbere Beschreibung, die
nur angibt, wie viele Moleküle links sind, und mehr könnte ein Druckmessgerät in jeder Hälfte nicht
erfassen, ist ein \term{Makrozustand}.
```
Proposed:
```tex
Eine gröbere Beschreibung, die
nur angibt, wie viele Moleküle links sind, ist ein \term{Makrozustand}; mehr könnte ein
Druckmessgerät in jeder Hälfte nicht erfassen.
```
Reason: a main clause ("und mehr könnte …") is wedged between subject and verb; the reader loses the sentence.

**F8** · Where: ch04_01.tex:120–121 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\val{s41-mn-fact4}/\val{s41-mn-den}=\val{s41-four-w2}$, den höchsten Stapel von
Abbildung~\ref{fig-ch04-spo-four}.
```
Proposed:
```tex
${}=\val{s41-mn-fact4}/\val{s41-mn-den}=\val{s41-four-w2}$; das ist der höchste Stapel in
Abbildung~\ref{fig-ch04-spo-four}.
```
Reason: an accusative apposition trails the result (§3c).

**F9** · Where: ch04_01.tex:122–123 · Severity: suggestion · Pattern: A
Now:
```tex
ein feines Gitter von Zellen,
aber das Abzählen ist von derselben Art.
```
Proposed:
```tex
ein feines Gitter von Zellen.
Das Abzählen bleibt aber von derselben Art.
```
Reason: ", und …, aber" chain of three clauses.

**F10** · Where: ch04_01.tex:125–127 · Severity: should-fix · Pattern: B
Now:
```tex
brauchen wir eine Annahme, die Grundannahme der
statistischen Thermodynamik, deren Folgerungen mit dem Experiment übereinstimmen, wo immer sie geprüft
wurden.
```
Proposed:
```tex
brauchen wir eine Annahme: die Grundannahme der
statistischen Thermodynamik. Ihre Folgerungen stimmen mit dem Experiment überein, wo immer sie geprüft
wurden.
```
Reason: apposition plus "deren" relative plus "wo immer" clause, all trailing.

**F11** · Where: ch04_01.tex:193–196 · Severity: should-fix · Pattern: B
Now:
```tex
Weil
$2=10^{\val{s41-log2}}$ ist (der Exponent ist $\log_{10}2$, die Hochzahl, mit der man 10 potenzieren muss, um 2 zu erhalten) und beim Potenzieren einer Potenz die Exponenten multipliziert werden, ist diese
Wahrscheinlichkeit gleich $10^{-\val{s41-mole-lg-m}\times10^{\val{s41-mole-lg-e}}}$, die Zahl vom
Anfang dieses Abschnitts.
```
Proposed:
```tex
Nun ist
$2=10^{\val{s41-log2}}$; der Exponent ist $\log_{10}2$, die Hochzahl, mit der man 10 potenzieren muss, um 2 zu erhalten. Weil beim Potenzieren einer Potenz die Exponenten multipliziert werden, ist diese
Wahrscheinlichkeit gleich $10^{-\val{s41-mole-lg-m}\times10^{\val{s41-mole-lg-e}}}$. Das ist die Zahl vom
Anfang dieses Abschnitts.
```
Reason: a parenthesis with its own apposition sits inside a two-part "weil" clause, and the result trails with a
further apposition.

**F12** · Where: ch04_01.tex:196–197 · Severity: suggestion · Pattern: E
Now:
```tex
Ein makroskopisches System ist demnach nie weit entfernt vom Makrozustand mit
den meisten Mikrozuständen anzutreffen
```
Proposed:
```tex
Ein makroskopisches System ist demnach nie weit vom Makrozustand mit
den meisten Mikrozuständen entfernt anzutreffen
```
Reason: "entfernt" belongs at the end of the middle field ("weit von X entfernt").

**F13** · Where: ch04_01.tex:203 · Severity: suggestion · Pattern: C
Now:
```tex
Dasselbe Abzählen gilt für die Energie, die die Moleküle eines Gases bei jedem Stoß austauschen.
```
Proposed:
```tex
Dasselbe Abzählen gilt für die Energie, die Gasmoleküle bei jedem Stoß austauschen.
```
Reason: "die die" (P3).

**F14** · Where: ch04_01.tex:241–242 · Severity: suggestion · Pattern: B
Now:
```tex
hat $S=k_\mathrm{B}\ln1=0$, den Ausgangspunkt des
dritten Hauptsatzes in Abschnitt~\ref{sec-ch04-thirdlaw}.
```
Proposed:
```tex
hat $S=k_\mathrm{B}\ln1=0$; davon geht der
dritte Hauptsatz in Abschnitt~\ref{sec-ch04-thirdlaw} aus.
```
Reason: accusative apposition trailing a value (§3c).

**F15** · Where: ch04_01.tex:274–275 · Severity: should-fix · Pattern: B
Now:
```tex
die Zahl der Mikrozustände für die Moleküle eines Mols mit
$2^N$ multipliziert, der riesigen Zahl vom Anfang dieses Abschnitts.
```
Proposed:
```tex
die Zahl der Mikrozustände für die Moleküle eines Mols mit
$2^N$, der riesigen Zahl vom Anfang dieses Abschnitts, multipliziert.
```
Reason: the apposition names $2^N$ and belongs directly after it, before the verb (§3c).

**F16** · Where: ch04_01.tex:324–325 · Severity: should-fix · Pattern: B
Now:
```tex
\ \mathrm{J\,K^{-1}}$ bei,
um einen Faktor von etwa
```
Proposed:
```tex
\ \mathrm{J\,K^{-1}}$ bei.
Das ist um einen Faktor von etwa
```
Reason: the comparison ("um einen Faktor … weniger als …, die … wenn …") trails after the verb particle "bei".

**F17** · Where: ch04_01.tex:336 · Severity: suggestion · Pattern: A
Now:
```tex
in einem Gefäß in einem Wasserbad ab, und Wärme geht zwischen dem System und seiner Umgebung über.
```
Proposed:
```tex
in einem Gefäß in einem Wasserbad ab. Dabei geht Wärme zwischen dem System und seiner Umgebung über.
```
Reason: ", und" chain; the second fact is a consequence and reads better as its own sentence.

**F18** · Where: ch04_01.tex:337 · Severity: suggestion · Pattern: A
Now:
```tex
aber keine Materie mit seiner Umgebung aus, und was immer es tut, die Umgebung erhält
```
Proposed:
```tex
aber keine Materie mit seiner Umgebung aus. Was immer es tut, die Umgebung erhält
```
Reason: ", und" followed by a concessive clause; a new sentence carries it better.

**F19** · Where: ch04_01.tex:338–339 · Severity: should-fix · Pattern: B
Now:
```tex
Wir nehmen die Umgebung als so groß an, dass sich ihre Temperatur nicht
ändert, wie die Luft eines Raums, ein See oder ein gut gerührtes Thermostatbad.
```
Proposed:
```tex
Wir nehmen die Umgebung, etwa die Luft eines Raums, einen See oder ein gut gerührtes
Thermostatbad, als so groß an, dass sich ihre Temperatur nicht ändert.
```
Reason: after "ändert" the "wie …" reads as a comparison of how the temperature changes; the examples name the
surroundings and belong next to them.

**F20** · Where: ch04_01.tex:359–360 · Severity: suggestion · Pattern: E
Now:
```tex
erhöht die Entropie der Umgebung, einer, der Wärme aufnimmt ($q>0$),
senkt sie.
```
Proposed:
```tex
erhöht die Entropie der Umgebung; ein Vorgang, der Wärme aufnimmt ($q>0$),
senkt sie.
```
Reason: the elliptic "einer, der" after a comma is English ("one that …").

**F21** · Where: ch04_01.tex:379–380 · Severity: suggestion · Pattern: B
Now:
```tex
${}=+\SI{\val{s41-qe-dSsur}}{\joule\per\kelvin\per\mole}$, etwa
\val{s41-qe-ratio}-mal so viel wie
```
Proposed:
```tex
${}=+\SI{\val{s41-qe-dSsur}}{\joule\per\kelvin\per\mole}$. Das ist etwa
\val{s41-qe-ratio}-mal so viel wie
```
Reason: a comparison trails the computed value.

**F22** · Where: ch04_01.tex:391–392 · Severity: suggestion · Pattern: A
Now:
```tex
ein abgeschlossenes System, und dessen
Entropieänderung
```
Proposed:
```tex
ein abgeschlossenes System. Dessen
Entropieänderung
```
Reason: ", und dessen …, die …, ist" packs a new subject with an apposition into the first sentence.

**F23** · Where: ch04_01.tex:424–425 · Severity: should-fix · Pattern: D
Now:
```tex
die am Anfang dieses Abschnitts genannt wurde, und für
alle praktischen Zwecke gilt der zweite Hauptsatz ausnahmslos.
```
Proposed:
```tex
die am Anfang dieses Abschnitts genannt wurde. In der
Praxis gilt der zweite Hauptsatz ausnahmslos.
```
Reason: "für alle praktischen Zwecke" is a calque of "for every practical purpose".

**F24** · Where: ch04_01.tex:448 · Severity: suggestion · Pattern: A
Now:
```tex
um, was der zweite Hauptsatz verbietet, es sei denn, Arbeit wird verrichtet, um die Übertragung anzutreiben, wie in einem Kühlschrank.
```
Proposed:
```tex
um. Das verbietet der zweite Hauptsatz, es sei denn, Arbeit treibt die Übertragung an, wie in einem Kühlschrank.
```
Reason: "was …, es sei denn, …, um …, wie …" chains four clauses onto the main clause.

**F25** · Where: ch04_01.tex:448 · Severity: should-fix · Pattern: C
Now:
```tex
in die Definition der Wärme aufgenommen; sie ist also eine Folge des zweiten Hauptsatzes.
```
Proposed:
```tex
in die Definition der Wärme aufgenommen; diese Regel ist also eine Folge des zweiten Hauptsatzes.
```
Reason: "sie" can point to the rule, the definition or the heat.

**F26** · Where: ch04_01.tex:450 · Severity: should-fix · Pattern: B
Now:
```tex
so fällt sie auf null, und in diesem Grenzfall geht Wärme reversibel über, bei einem nur infinitesimalen Temperaturunterschied, wie Abschnitt~\ref{sec-ch02-work} es für eine reversible
```
Proposed:
```tex
so fällt sie auf null. In diesem Grenzfall geht Wärme bei einem nur infinitesimalen Temperaturunterschied reversibel über, wie Abschnitt~\ref{sec-ch02-work} es für eine reversible
```
Reason: the condition "bei einem … Temperaturunterschied" trails after the verb particle; with the ", und" chain the
sentence runs to 45 words.

**F27** · Where: ch04_01.tex:495–497 · Severity: suggestion · Pattern: E
Now:
```tex
gesunken; die Entropieänderung des
Kaffees über seine ganze Abkühlung, während seine Temperatur fällt, berechnet
Abschnitt~\ref{sec-ch04-entropy}.
```
Proposed:
```tex
gesunken. Wie sich die Entropie des Kaffees über die
ganze Abkühlung ändert, während seine Temperatur fällt, berechnet
Abschnitt~\ref{sec-ch04-entropy}.
```
Reason: a long object fronted before verb and subject ("… berechnet Abschnitt") is hard to parse.

### ch04_02.tex

**F28** · Where: ch04_02.tex:5–7 · Severity: should-fix · Pattern: A
Now:
```tex
\keyidea{Die Entropieänderung eines Systems ist die Summe der Wärme, die es auf einem reversiblen Weg
aufnimmt, jede Portion geteilt durch die Temperatur des Systems, und jeder solche Weg zwischen zwei
Zuständen ergibt dieselbe Summe.}
```
Proposed:
```tex
\keyidea{Die Entropieänderung eines Systems ist die Summe der Wärmeportionen, die es auf einem
reversiblen Weg aufnimmt, jede geteilt durch die Temperatur des Systems. Jeder solche Weg zwischen
zwei Zuständen ergibt dieselbe Summe.}
```
Reason: "jede Portion" has no antecedent in "Summe der Wärme", and ", und" joins a second statement.

**F29** · Where: ch04_02.tex:17–18 · Severity: suggestion · Pattern: C
Now:
```tex
Entropieänderung eines Gases berechnen, das expandiert, einer Flüssigkeit, die sich erwärmt, oder eines
Festkörpers, der schmilzt.
```
Proposed:
```tex
Entropieänderung eines expandierenden Gases, einer sich erwärmenden Flüssigkeit oder eines
schmelzenden Festkörpers berechnen.
```
Reason: three relative clauses pushed past the verb; short participles read naturally here.

**F30** · Where: ch04_02.tex:65–66 · Severity: suggestion · Pattern: C
Now:
```tex
indem wir zwei Wegen zwischen denselben Zuständen folgen, auf denen verschieden viel Wärme
aufgenommen wird, die aber dieselbe Entropieänderung ergeben.
```
Proposed:
```tex
indem wir zwei Wegen zwischen denselben Zuständen folgen. Auf ihnen wird verschieden viel Wärme
aufgenommen, sie ergeben aber dieselbe Entropieänderung.
```
Reason: two relative clauses on "Wegen" with "Wärme" in between; "die" first suggests the heat.

**F31** · Where: ch04_02.tex:83–84 · Severity: suggestion · Pattern: D
Now:
```tex
genau wie Gl.~\ref{eq-ch02-wrev-p} die Arbeit geschrieben
hat.
```
Proposed:
```tex
genau wie die Arbeit in
Gl.~\ref{eq-ch02-wrev-p}.
```
Reason: "wie Gl. … die Arbeit geschrieben hat" renders "as Eq. … wrote the work".

**F32** · Where: ch04_02.tex:87 · Severity: should-fix · Pattern: A
Now:
```tex
Verhältnisses über 1 positiv ist, und eine Kompression senkt sie.
```
Proposed:
```tex
Verhältnisses über 1 positiv ist; eine Kompression senkt sie.
```
Reason: after the "weil" clause, ", und eine Kompression senkt sie" reads at first as part of the reason.

**F33** · Where: ch04_02.tex:88–90 · Severity: should-fix · Pattern: B
Now:
```tex
$R\ln 2=\SI{\val{s42-iso-Rln2}}{\joule\per\kelvin\per\mole}$, den Wert, den
Abschnitt~\ref{sec-ch04-spontaneous} durch Abzählen der Orte gefunden hat, die jedem Molekül
offenstehen (Gl.~\ref{eq-ch04-spo-double}).
```
Proposed:
```tex
$R\ln 2=\SI{\val{s42-iso-Rln2}}{\joule\per\kelvin\per\mole}$. Denselben Wert hat
Abschnitt~\ref{sec-ch04-spontaneous} durch Abzählen der Orte gefunden, die jedem Molekül
offenstehen (Gl.~\ref{eq-ch04-spo-double}).
```
Reason: ", den Wert, den …" trailing apposition with a second relative clause on it.

**F34** · Where: ch04_02.tex:103 · Severity: should-fix · Pattern: A
Now:
```tex
Endzustand der reversiblen isothermen Verdopplung, und weil die Entropie eine Zustandsfunktion ist,
```
Proposed:
```tex
Endzustand der reversiblen isothermen Verdopplung. Weil die Entropie eine Zustandsfunktion ist,
```
Reason: ", und weil …, ist …, obwohl …" makes one 45-word sentence of two statements.

**F35** · Where: ch04_02.tex:105–106 · Severity: should-fix · Pattern: A
Now:
```tex
Hier ist $\Delta S$ nicht gleich $q/T$, weil
Gl.~\ref{eq-ch04-ent-def} die Wärme eines reversiblen Wegs verlangt, und eine Expansion ins Vakuum ist
```
Proposed:
```tex
Hier ist $\Delta S$ nicht gleich $q/T$, denn
Gl.~\ref{eq-ch04-ent-def} verlangt die Wärme eines reversiblen Wegs, und eine Expansion ins Vakuum ist
```
Reason: the second reason switches from "weil" word order to main-clause order and reads as a new main clause;
with "denn" both reasons are parallel.

**F36** · Where: ch04_02.tex:113–114 · Severity: suggestion · Pattern: A
Now:
```tex
an Entropie (Gl.~\ref{eq-ch04-spo-sur}), und die
Gesamtänderung, $\Delta S_\mathrm{ges}=\Delta S+\Delta S_\mathrm{Umg}$, ist null.
```
Proposed:
```tex
an Entropie (Gl.~\ref{eq-ch04-spo-sur}). Die
Gesamtänderung $\Delta S_\mathrm{ges}=\Delta S+\Delta S_\mathrm{Umg}$ ist null.
```
Reason: ", und" chain with a comma-enclosed formula; the formula stands directly after its noun without commas.

**F37** · Where: ch04_02.tex:155 · Severity: should-fix · Pattern: B
Now:
```tex
Verdopplung der absoluten Temperatur dieselbe Entropie hinzu, $C_p\ln 2$.
```
Proposed:
```tex
Verdopplung der absoluten Temperatur dieselbe Entropie $C_p\ln 2$ hinzu.
```
Reason: the formula names the entropy and stands after the verb particle (§3c, P4).

**F38** · Where: ch04_02.tex:187–188 · Severity: should-fix · Pattern: E
Now:
```tex
$V_\mathrm{i}$ nach $T_\mathrm{f}$ und $V_\mathrm{f}$ übergeht, und eine molare Wärmekapazität
$C_{V,\mathrm{m}}$, die zwischen $T_\mathrm{i}$ und $T_\mathrm{f}$ konstant bleibt.
```
Proposed:
```tex
$V_\mathrm{i}$ nach $T_\mathrm{f}$ und $V_\mathrm{f}$ übergeht. Seine molare Wärmekapazität
$C_{V,\mathrm{m}}$ bleibe zwischen $T_\mathrm{i}$ und $T_\mathrm{f}$ konstant.
```
Reason: "Wir nehmen … an, das …, und eine molare Wärmekapazität" attaches the second object after the separated
verb particle; the reader expects it to belong to the relative clause.

**F39** · Where: ch04_02.tex:225–227 · Severity: suggestion · Pattern: E
Now:
```tex
Geteilt
durch die Temperatur, bei der sie aufgenommen wird, ergibt die Wärme jeder der beiden Expansionen
dieselben
```
Proposed:
```tex
Die
Wärme jeder der beiden Expansionen, geteilt durch die Temperatur, bei der sie aufgenommen wird, ergibt
dieselben
```
Reason: "sie" comes before the noun it refers to (English order).

**F40** · Where: ch04_02.tex:236–238 · Severity: should-fix · Pattern: B
Now:
```tex
$C_{V,\mathrm{m}}\ln(T_\mathrm{f}/T_\mathrm{i})=-R\ln(V_\mathrm{f}/V_\mathrm{i})$, die Gleichung aus
Herleitung~\ref{der-ch02-adi-rev}, aus der Gl.~\ref{eq-ch02-adi-tv} folgte, jetzt ohne jedes
Arbeitsintegral erreicht.
```
Proposed:
```tex
$C_{V,\mathrm{m}}\ln(T_\mathrm{f}/T_\mathrm{i})=-R\ln(V_\mathrm{f}/V_\mathrm{i})$. Das ist die Gleichung aus
Herleitung~\ref{der-ch02-adi-rev}, aus der Gl.~\ref{eq-ch02-adi-tv} folgte, diesmal ohne jedes
Arbeitsintegral erreicht.
```
Reason: apposition, relative clause and participle all trail the formula.

**F41** · Where: ch04_02.tex:241 · Severity: suggestion · Pattern: A
Now:
```tex
nach Gl.~\ref{eq-ch02-cap-cpcv}, und das ist Gl.~\ref{eq-ch04-ent-heat}.
```
Proposed:
```tex
nach Gl.~\ref{eq-ch02-cap-cpcv}. Das ist Gl.~\ref{eq-ch04-ent-heat}.
```
Reason: third ", und" in one sentence.

**F42** · Where: ch04_02.tex:272–273 · Severity: should-fix · Pattern: B
Now:
```tex
gewinnt $\Delta_\mathrm{sub}S=\SI{\val{s42-sub-S}}{\joule\per\kelvin\per\mole}$, mehr, als irgendeine
Flüssigkeit dieses Abschnitts beim Sieden gewinnt, weil
```
Proposed:
```tex
gewinnt $\Delta_\mathrm{sub}S=\SI{\val{s42-sub-S}}{\joule\per\kelvin\per\mole}$. Das ist mehr, als irgendeine
Flüssigkeit dieses Abschnitts beim Sieden gewinnt, weil
```
Reason: ", mehr, als …, weil …" trails the value.

**F43** · Where: ch04_02.tex:277–278 · Severity: suggestion · Pattern: F
Now:
```tex
in einen Dampf, der bei \val{s42-atm}~atm etwa
\SI{\val{s42-w-Vvap}}{\litre} pro Mol einnimmt, sodass
```
Proposed:
```tex
in einen Dampf, der bei \val{s42-atm}~atm etwa
\SI{\val{s42-w-Vvap}}{\litre} pro Mol füllt, sodass
```
Reason: "einnimmt" twice in one sentence.

**F44** · Where: ch04_02.tex:281–282 · Severity: suggestion · Pattern: G
Now:
```tex
Für eine Verdampfung ergibt die Druckform von Gl.~\ref{eq-ch04-ent-iso} für die Änderung
der Entropie des Dampfs von \val{s42-atm}~atm auf $p^\circ$ nur
```
Proposed:
```tex
Bringen wir den Dampf einer Verdampfung von \val{s42-atm}~atm auf $p^\circ$, so ändert sich seine
Entropie nach der Druckform von Gl.~\ref{eq-ch04-ent-iso} nur um
```
Reason: "für … ergibt … für die Änderung der Entropie des Dampfs" is nominal and doubles "für".

**F45** · Where: ch04_02.tex:287–288 · Severity: suggestion · Pattern: A
Now:
```tex
ohne zu gefrieren, und wenn solches unterkühltes Wasser
bei \SI{\val{s42-p1-T}}{\kelvin} plötzlich zu Eis wird, ist die Flüssigkeit
```
Proposed:
```tex
ohne zu gefrieren. Wird solches unterkühltes Wasser
bei \SI{\val{s42-p1-T}}{\kelvin} plötzlich zu Eis, so ist die Flüssigkeit
```
Reason: ", und wenn …, ist …" chain.

**F46** · Where: ch04_02.tex:360–361 · Severity: should-fix · Pattern: A
Now:
```tex
festgehalten, in der Flüssigkeit
kann es sich
```
Proposed:
```tex
festgehalten. In der Flüssigkeit
kann es sich
```
Reason: two main clauses joined by a bare comma, followed by a third with ", und": 45 words.

**F47** · Where: ch04_02.tex:369–370 · Severity: suggestion · Pattern: A
Now:
```tex
\SI{\val{s42-tr-Tblo}}{\kelvin} und \SI{\val{s42-tr-Tbhi}}{\kelvin}, und ihre
Verdampfungsentropien liegen
```
Proposed:
```tex
\SI{\val{s42-tr-Tblo}}{\kelvin} und \SI{\val{s42-tr-Tbhi}}{\kelvin}. Ihre
Verdampfungsentropien liegen
```
Reason: ", und" chain carrying two ranges and a mean.

**F48** · Where: ch04_02.tex:399–400 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{\val{s42-qe-est}}{\kilo\joule\per\mole}$, gegenüber den gemessenen
\SI{\val{s42-qe-meas}}{\kilo\joule\per\mole}, ein Unterschied von \val{s42-qe-pct}\,\%.
```
Proposed:
```tex
${}=\SI{\val{s42-qe-est}}{\kilo\joule\per\mole}$. Gemessen wurden
\SI{\val{s42-qe-meas}}{\kilo\joule\per\mole}, ein Unterschied von \val{s42-qe-pct}\,\%.
```
Reason: two appositions trail the result.

**F49** · Where: ch04_02.tex:404 · Severity: suggestion · Pattern: B
Now:
```tex
(Abbildung~\ref{fig-ch04-ent-trouton}), Wasser bei
```
Proposed:
```tex
(Abbildung~\ref{fig-ch04-ent-trouton}): Wasser bei
```
Reason: the values trail without a link; a colon announces them.

**F50** · Where: ch04_02.tex:412 · Severity: should-fix · Pattern: C
Now:
```tex
sondern eine Zählung der Anordnungen, die die Wasserstoffbrücken ausschließen.
```
Proposed:
```tex
sondern eine Zählung der Anordnungen, die durch die Wasserstoffbrücken ausgeschlossen sind.
```
Reason: "die die" with two plurals: the arrangements could exclude the hydrogen bonds or the reverse.

**F51** · Where: ch04_02.tex:426–430 · Severity: suggestion · Pattern: D
Now:
```tex
Den Stickstoffdampf bei
konstanter Temperatur auf dieses größere Volumen zu expandieren, würde nach Gl.~\ref{eq-ch04-ent-iso}
den Betrag
$R\ln(\val{s42-tr-bz-Tb}/\val{s42-tr-n2-Tb})=\SI{\val{s42-tr-n2-corr}}{\joule\per\kelvin\per\mole}$
hinzufügen, was Stickstoff
```
Proposed:
```tex
Ließe man den Stickstoffdampf bei
konstanter Temperatur auf dieses größere Volumen expandieren, so käme nach Gl.~\ref{eq-ch04-ent-iso}
der Betrag
$R\ln(\val{s42-tr-bz-Tb}/\val{s42-tr-n2-Tb})=\SI{\val{s42-tr-n2-corr}}{\joule\per\kelvin\per\mole}$
hinzu, was Stickstoff
```
Reason: transitive "ein Gas expandieren" as infinitive subject renders "Expanding the vapor would add".

**F52** · Where: ch04_02.tex:466–468 · Severity: suggestion · Pattern: D
Now:
```tex
so treffen sich die beiden gleichen
Portionen bei der mittleren Temperatur, \SI{\val{s42-mx-Tf}}{\kelvin}
(\SI{\val{s42-mx-Tfc}}{\degreeCelsius}), und
```
Proposed:
```tex
so stellt sich bei den beiden gleichen
Portionen die mittlere Temperatur \SI{\val{s42-mx-Tf}}{\kelvin}
(\SI{\val{s42-mx-Tfc}}{\degreeCelsius}) ein, und
```
Reason: "sich bei einer Temperatur treffen" renders "meet at"; the value now stands next to its noun.

**F53** · Where: ch04_02.tex:482 · Severity: suggestion · Pattern: A
Now:
```tex
seine Entropie um \SI{\val{s42-hb-Ssur}}{\joule\per\kelvin}, und die Summe steigt um
```
Proposed:
```tex
seine Entropie um \SI{\val{s42-hb-Ssur}}{\joule\per\kelvin}. Die Gesamtentropie steigt um
```
Reason: ", und die Summe" leaves open what is summed; the English means the total.

**F54** · Where: ch04_02.tex:487–489 · Severity: should-fix · Pattern: C
Now:
```tex
Das Gefrieren von unterkühltem Wasser, das von selbst abläuft, obwohl die Entropie des Wassers sinkt,
folgt demselben Muster; seine Umgebung erhält die beim Gefrieren freigesetzte Wärme bei der tiefen
Temperatur, und die Vertiefungsaufgaben am Ende des Kapitels rechnen es durch.
```
Proposed:
```tex
Das Gefrieren von unterkühltem Wasser läuft von selbst ab, obwohl die Entropie des Wassers sinkt, und
folgt demselben Muster: Die Umgebung erhält die beim Gefrieren freigesetzte Wärme bei der tiefen
Temperatur. Die Vertiefungsaufgaben am Ende des Kapitels rechnen diesen Fall durch.
```
Reason: "das", "seine" and "es" can each point to "Gefrieren" or "Wasser".

### ch04_03.tex

**F55** · Where: ch04_03.tex:22 · Severity: suggestion · Pattern: D
Now:
```tex
Ein Dampfkraftwerk ist eine, ebenso der
```
Proposed:
```tex
Ein Dampfkraftwerk ist eine solche Maschine, ebenso der
```
Reason: bare "ist eine" renders "is one" and reads colloquial.

**F56** · Where: ch04_03.tex:26–27 · Severity: should-fix · Pattern: B
Now:
```tex
Der heiße Körper wird als \term{Wärmereservoir} idealisiert, ein Körper, der so groß ist, dass
sich seine Temperatur nicht ändert, wenn er Wärme abgibt oder aufnimmt.
```
Proposed:
```tex
Der heiße Körper wird als \term{Wärmereservoir} idealisiert: als ein Körper, der so groß ist,
dass sich seine Temperatur nicht ändert, wenn er Wärme abgibt oder aufnimmt.
```
Reason: the definition trails the verb as a bare ", ein Körper, der" apposition (P3).

**F57** · Where: ch04_03.tex:38 · Severity: suggestion · Pattern: F
Now:
```tex
an der Turbine verlässt die Arbeit die Anlage, und im Kondensator verlässt $q_\mathrm{k}$ die Anlage, während
```
Proposed:
```tex
an der Turbine verlässt die Arbeit die Anlage, im Kondensator $q_\mathrm{k}$, während
```
Reason: "verlässt … die Anlage" twice in one sentence.

**F58** · Where: ch04_03.tex:83 · Severity: should-fix · Pattern: B
Now:
```tex
verlangen, eine Maschine, die überhaupt keine Wärme abgibt.
```
Proposed:
```tex
verlangen, also eine Maschine, die überhaupt keine Wärme abgibt.
```
Reason: the apposition trails a formula after the verb; "also" makes the link explicit.

**F59** · Where: ch04_03.tex:87–88 · Severity: should-fix · Pattern: C
Now:
```tex
diesen zweiten Pfeil aus, und der Carnot-Prozess zeigt, warum das so ist und wie schmal er sich machen
lässt.
```
Proposed:
```tex
diesen zweiten Pfeil aus. Der Carnot-Prozess zeigt, warum das so ist und wie schmal sich der Pfeil
machen lässt.
```
Reason: "er" can point to the Carnot cycle or the arrow.

**F60** · Where: ch04_03.tex:93–94 · Severity: suggestion · Pattern: B
Now:
```tex
das mit der Wärme als Ursache der großen Bewegungen auf der Erde beginnt, von den Winden bis
zu den Flüssen (Abbildung~\ref{fig-ch04-car-plate}).
```
Proposed:
```tex
das mit der Wärme als Ursache der großen Bewegungen auf der Erde, von den Winden bis zu den
Flüssen, beginnt (Abbildung~\ref{fig-ch04-car-plate}).
```
Reason: the examples name the "Bewegungen" and trail after the verb (§3c).

**F61** · Where: ch04_03.tex:103–105 · Severity: should-fix · Pattern: A
Now:
```tex
gebracht hatte, und Carnots Gedanken gingen
später in die Thermodynamik von Clausius und von William Thomson ein, der 1892 zum Baron Kelvin erhoben
wurde und besser als Lord Kelvin bekannt ist.
```
Proposed:
```tex
gebracht hatte. Carnots Gedanken gingen
später in die Thermodynamik von Clausius und von William Thomson ein; Thomson wurde 1892 zum Baron
Kelvin erhoben und ist besser als Lord Kelvin bekannt.
```
Reason: a 50-word chain of "nachdem", ", und" and a relative clause.

**F62** · Where: ch04_03.tex:128 · Severity: should-fix · Pattern: B
Now:
```tex
(Regen, Schnee, Hagel, Donner und Blitz), die Bedeutung, die in „Meteorologie“ fortlebt; sein
```
Proposed:
```tex
(Regen, Schnee, Hagel, Donner und Blitz); diese Bedeutung lebt in „Meteorologie“ fort. Sein
```
Reason: ", die Bedeutung, die …" trailing apposition (P3).

**F63** · Where: ch04_03.tex:139–140 · Severity: suggestion · Pattern: D
Now:
```tex
adiabatisch zurück auf Zustand~1
komprimiert, was es auf $T_\mathrm{w}$ erwärmt.
```
Proposed:
```tex
adiabatisch zurück auf Zustand~1
komprimiert und dabei auf $T_\mathrm{w}$ erwärmt.
```
Reason: "was es … erwärmt" renders "which warms it".

**F64** · Where: ch04_03.tex:144–145 · Severity: should-fix · Pattern: B
Now:
```tex
Wärme ab, eine irreversible
Zustandsänderung (Abschnitt~\ref{sec-ch04-spontaneous}).
```
Proposed:
```tex
Wärme ab; das wäre eine irreversible
Zustandsänderung (Abschnitt~\ref{sec-ch04-spontaneous}).
```
Reason: ", eine irreversible Zustandsänderung" trailing apposition to a whole clause.

**F65** · Where: ch04_03.tex:163 · Severity: suggestion · Pattern: D
Now:
```tex
\SI{\val{s43-cy-Tc}}{\kelvin}, und sein erster Schritt expandiert das Gas um den Faktor
```
Proposed:
```tex
\SI{\val{s43-cy-Tc}}{\kelvin}. Im ersten Schritt expandiert das Gas um den Faktor
```
Reason: "ein Schritt expandiert das Gas" renders "its first step expands the gas".

**F66** · Where: ch04_03.tex:202 · Severity: should-fix · Pattern: B
Now:
```tex
wobei die letzte Zeile $\ln(a/b)=-\ln(b/a)$ verwendet, die Regel für den Logarithmus eines Quotienten aus Abschnitt~\ref{sec-ch04-spontaneous} mit $\ln1=0$.
```
Proposed:
```tex
wobei die letzte Zeile $\ln(a/b)=-\ln(b/a)$ verwendet; das folgt aus der Regel für den Logarithmus eines Quotienten aus Abschnitt~\ref{sec-ch04-spontaneous} mit $\ln1=0$.
```
Reason: the apposition names the formula but trails after the verb (§3c).

**F67** · Where: ch04_03.tex:212 · Severity: suggestion · Pattern: A
Now:
```tex
${}=(V_1/V_4)^{R/C_{V,\mathrm{m}}}$, und erheben wir beide Seiten
```
Proposed:
```tex
${}=(V_1/V_4)^{R/C_{V,\mathrm{m}}}$. Erheben wir beide Seiten
```
Reason: ", und" followed by a conditional "erheben wir …, so …" clause.

**F68** · Where: ch04_03.tex:240–241 · Severity: should-fix · Pattern: B
Now:
```tex
so nähert sich der Wirkungsgrad dem Wert 1, eine Grenze, die kein reales
kaltes Reservoir erreicht.
```
Proposed:
```tex
so nähert sich der Wirkungsgrad dem Wert 1. Kein reales kaltes Reservoir
erreicht diese Grenze.
```
Reason: ", eine Grenze, die …" trailing apposition; the relative clause "die kein … erreicht" can also be read with
"die" as subject.

**F69** · Where: ch04_03.tex:246 · Severity: suggestion · Pattern: B
Now:
```tex
jeder Term die Entropieänderung des Gases auf seiner Isotherme, für unseren Zyklus
```
Proposed:
```tex
jeder Term die Entropieänderung des Gases auf seiner Isotherme. Für unseren Zyklus sind das
```
Reason: the values trail after the predicate with no verb of their own.

**F70** · Where: ch04_03.tex:254–256 · Severity: should-fix · Pattern: C
Now:
```tex
in schmale Streifen, und jeder Streifen, an seinen Schnittstellen mit dem Weg durch zwei
kurze Isothermen geschlossen, ist ein kleiner Carnot-Prozess, dessen Wärmen, geteilt durch ihre
Temperaturen, zusammen null ergeben.
```
Proposed:
```tex
in schmale Streifen. Schließen wir jeden Streifen an seinen Schnittstellen mit dem Weg durch zwei
kurze Isothermen, so ist er ein kleiner Carnot-Prozess; seine Wärmen, geteilt durch ihre
Temperaturen, ergeben zusammen null.
```
Reason: participle insertion between subject and verb, then a "dessen" clause with another insertion.

**F71** · Where: ch04_03.tex:257 · Severity: should-fix · Pattern: B
Now:
```tex
die Summe entlang ihrer äußeren Ränder, eines Zickzackwegs, der im Grenzfall schmaler
```
Proposed:
```tex
die Summe entlang ihrer äußeren Ränder. Diese bilden einen Zickzackweg, der im Grenzfall schmaler
```
Reason: genitive apposition ", eines Zickzackwegs, der …" with a long relative clause.

**F72** · Where: ch04_03.tex:259 · Severity: suggestion · Pattern: B
Now:
```tex
für jeden reversiblen Zyklus, die allgemeine Form der Prüfung mit zwei
```
Proposed:
```tex
für jeden reversiblen Zyklus; das ist die allgemeine Form der Prüfung mit zwei
```
Reason: trailing apposition to a whole statement.

**F73** · Where: ch04_03.tex:288–291 · Severity: suggestion · Pattern: A
Now:
```tex
Reibung
verwandelt einen Teil der Arbeit wieder in Wärme, und Wärme, die über einen endlichen
Temperaturunterschied fließt, von einer Flamme in ein Kesselrohr oder von Dampf in Kühlwasser, erzeugt
Entropie,
```
Proposed:
```tex
Zum einen
verwandelt Reibung einen Teil der Arbeit wieder in Wärme. Zum anderen erzeugt jeder Wärmefluss über einen
endlichen Temperaturunterschied, etwa von einer Flamme in ein Kesselrohr oder von Dampf in Kühlwasser,
Entropie,
```
Reason: ", und" joins the two reasons, and the second subject carries a relative clause plus a 12-word insertion
before its verb.

**F74** · Where: ch04_03.tex:298–299 · Severity: should-fix · Pattern: B
Now:
```tex
dass $T_\mathrm{k}/T_\mathrm{w}$ gleich $-q_\mathrm{k}/q_\mathrm{w}$ ist, der von einer reversiblen
Maschine abgegebenen Wärme geteilt durch die aufgenommene.
```
Proposed:
```tex
dass $T_\mathrm{k}/T_\mathrm{w}$ gleich $-q_\mathrm{k}/q_\mathrm{w}$ ist, also gleich der von einer
reversiblen Maschine abgegebenen Wärme geteilt durch die aufgenommene.
```
Reason: a dative apposition trails after the verb with nothing to show what it explains.

**F75** · Where: ch04_03.tex:334 · Severity: suggestion · Pattern: C
Now:
```tex
In einem überkritischen Kohlekraftwerk, das das US-Energieministerium als Referenzfall entworfen hat,
```
Proposed:
```tex
In einem überkritischen Kohlekraftwerk, einem Referenzentwurf des US-Energieministeriums,
```
Reason: "das das" (P3); the apposition is the wording already used for the same plant in this section.

**F76** · Where: ch04_03.tex:374–375 · Severity: should-fix · Pattern: E
Now:
```tex
durch die Kondensatorrohre, und der Preis dieses Unterschieds sind, zusammen mit der Erwärmung des
Kühlwassers, die
```
Proposed:
```tex
durch die Kondensatorrohre. Dieser Unterschied kostet, zusammen mit der Erwärmung des
Kühlwassers, die
```
Reason: "der Preis … sind … die … Prozentpunkte" has a singular subject with a plural verb and the predicate last.

**F77** · Where: ch04_03.tex:398–399 · Severity: suggestion · Pattern: B
Now:
```tex
bewertet, also des Verhältnisses der gewünschten
Wärme zu der Arbeit, die wir aufwenden.
```
Proposed:
```tex
bewertet. Das ist das Verhältnis der gewünschten
Wärme zu der Arbeit, die wir aufwenden.
```
Reason: the definition trails the verb as a genitive apposition.

**F78** · Where: ch04_03.tex:406 · Severity: should-fix · Pattern: C
Now:
```tex
Ein Kompressor erhöht dann seinen Druck und mit ihm die Temperatur
```
Proposed:
```tex
Ein Kompressor erhöht dann den Druck des Dampfs und mit ihm die Temperatur
```
Reason: "seinen Druck" reads as the compressor's own pressure.

**F79** · Where: ch04_03.tex:440 · Severity: suggestion · Pattern: F
Now:
```tex
Beide Grenzen wachsen unbegrenzt, wenn
```
Proposed:
```tex
Beide Obergrenzen werden beliebig groß, wenn
```
Reason: "Grenzen … unbegrenzt" repeats the stem; the locked phrase "wachsen über alle Grenzen" (termbase G) would
repeat it too (see "For OS").

**F80** · Where: ch04_03.tex:453–454 · Severity: should-fix · Pattern: E
Now:
```tex
Luft-Wärmepumpen im Mittel \val{s43-hp-spf}-mal so viel Wärme, wie sie an Strom verbrauchten (diese Jahresarbeitszahl lag bei einzelnen Geräten zwischen \val{s43-hp-spf-lo} und \val{s43-hp-spf-hi}), und Erdwärmepumpen
\val{s43-hp-spf-gnd}-mal so viel.
```
Proposed:
```tex
Luft-Wärmepumpen im Mittel \val{s43-hp-spf}-mal so viel Wärme, wie sie an Strom verbrauchten, Erdwärmepumpen
\val{s43-hp-spf-gnd}-mal so viel. Bei einzelnen Luft-Wärmepumpen lag diese Jahresarbeitszahl zwischen \val{s43-hp-spf-lo} und \val{s43-hp-spf-hi}.
```
Reason: after a long parenthesis the gapped ", und Erdwärmepumpen … so viel" has lost its verb; the range belongs to
the air-source units (as in the English) and gets its own sentence.

**F81** · Where: ch04_03.tex:465–466 · Severity: suggestion · Pattern: E
Now:
```tex
steigt die Grenze auf \val{s43-hp-copC-gnd}, wovon die gemessenen
\val{s43-hp-spf-gnd} etwa \val{s43-hp-frac-gnd}\,\% sind.
```
Proposed:
```tex
steigt die Grenze auf \val{s43-hp-copC-gnd}; die gemessenen
\val{s43-hp-spf-gnd} sind davon etwa \val{s43-hp-frac-gnd}\,\%.
```
Reason: "wovon … sind" renders "of which … is"; it also places two numbers side by side (§3a).

**F82** · Where: ch04_03.tex:471–472 · Severity: suggestion · Pattern: F
Now:
```tex
Der zweite Hauptsatz, den Abschnitt~\ref{sec-ch04-spontaneous} als $\Delta S_\mathrm{ges}\geq0$
ausgesprochen hat, hat außerdem
```
Proposed:
```tex
Für den zweiten Hauptsatz, den Abschnitt~\ref{sec-ch04-spontaneous} als $\Delta S_\mathrm{ges}\geq0$
ausgesprochen hat, gibt es außerdem
```
Reason: "ausgesprochen hat, hat" (same verb twice in a row).

**F83** · Where: ch04_03.tex:519–520 · Severity: suggestion · Pattern: F
Now:
```tex
nicht einmal eine einheitliche Temperatur, während man jedem Reservoir, das Wärme liefert, eine
zuschreibt.
```
Proposed:
```tex
nicht einmal eine einheitliche Temperatur; jedem Reservoir, das Wärme liefert, schreibt man dagegen
eine zu.
```
Reason: "Während … während" in one sentence, the first temporal, the second contrastive.

**F84** · Where: ch04_03.tex:535 · Severity: should-fix · Pattern: C
Now:
```tex
eintreten und die \SI{\val{s43-cl-qc-mag}}{\mega\joule}, die es nicht in Strom umwandelt, es bei der Kondensatortemperatur verlassen, $q_\mathrm{k}=\SI{\val{s43-cl-qc}}{\mega\joule}$.
```
Proposed:
```tex
eintreten und dass die \SI{\val{s43-cl-qc-mag}}{\mega\joule}, die das Kraftwerk nicht in Strom umwandelt, es bei der Kondensatortemperatur verlassen ($q_\mathrm{k}=\SI{\val{s43-cl-qc}}{\mega\joule}$).
```
Reason: two "es" with different reference in one clause; the formula trails as a bare apposition.

### ch04_04.tex

**F85** · Where: ch04_04.tex:26–27 · Severity: suggestion · Pattern: E
Now:
```tex
Kristalls, in dem jedes Molekül an seinem Platz und in seiner Orientierung sitzt, mit einer einzigen
Anordnung niedrigster Energie, bleibt nur ein Mikrozustand übrig.
```
Proposed:
```tex
Kristalls mit einer einzigen Anordnung niedrigster Energie, in dem jedes Molekül an seinem Platz und in
seiner Orientierung sitzt, bleibt nur ein Mikrozustand übrig.
```
Reason: "mit einer einzigen Anordnung" is cut off from its noun by the relative clause.

**F86** · Where: ch04_04.tex:44–45 · Severity: should-fix · Pattern: B
Now:
```tex
~\mathrm{J\,K^{-1}}$, eine Entropie weit unter allem,
was ein Kalorimeter nachweisen kann.
```
Proposed:
```tex
~\mathrm{J\,K^{-1}}$. Diese Entropie liegt weit unter
allem, was ein Kalorimeter nachweisen kann.
```
Reason: ", eine Entropie weit unter allem, was …" trailing apposition.

**F87** · Where: ch04_04.tex:60 · Severity: suggestion · Pattern: A
Now:
```tex
abgekühlt werden, und Wärmekapazitäten, an beiden Formen gemessen, können das prüfen.
```
Proposed:
```tex
abgekühlt werden. Wärmekapazitäten, an beiden Formen gemessen, können das prüfen.
```
Reason: third clause of an ", aber …, und" chain.

**F88** · Where: ch04_04.tex:90–91 · Severity: suggestion · Pattern: A
Now:
```tex
nie aber bis zum Nullpunkt selbst, und die
Entropie unterhalb
```
Proposed:
```tex
nie aber bis zum Nullpunkt selbst. Die
Entropie unterhalb
```
Reason: ", und" joins the consequence as a third clause.

**F89** · Where: ch04_04.tex:94–95 · Severity: should-fix · Pattern: C
Now:
```tex
Das Gesetz, das diese Lücke füllt, das \term{Debyesche $T^3$-Gesetz}, beschreibt, wie die
Wärmekapazität eines Kristalls verschwindet.
```
Proposed:
```tex
Diese Lücke füllt das \term{Debyesche $T^3$-Gesetz}. Es beschreibt, wie die
Wärmekapazität eines Kristalls verschwindet.
```
Reason: subject, relative clause and apposition ("Das Gesetz, das …, das …") before the verb.

**F90** · Where: ch04_04.tex:127 · Severity: should-fix · Pattern: B
Now:
```tex
ein Drittel der dortigen Wärmekapazität, eine kleine Zahl, wenn die Messungen tief genug reichen.
```
Proposed:
```tex
ein Drittel der dortigen Wärmekapazität. Reichen die Messungen tief genug, so ist das eine kleine Zahl.
```
Reason: ", eine kleine Zahl, wenn …" trailing apposition with a condition.

**F91** · Where: ch04_04.tex:142 · Severity: suggestion · Pattern: B
Now:
```tex
Das Integral ist die Summe dieser Flächen, die Trapezregel, und je
```
Proposed:
```tex
Das Integral ist die Summe dieser Flächen; diese Näherung heißt Trapezregel. Je
```
Reason: the apposition "die Trapezregel" reads as if the integral were the rule.

**F92** · Where: ch04_04.tex:155–157 · Severity: should-fix · Pattern: D
Now:
```tex
Teilbild~(b) zeigt die laufende Summe, die
Entropie selbst, die durch den Kristall stetig ansteigt, beim Schmelzen eine Stufe macht und
durch die Flüssigkeit wieder ansteigt.
```
Proposed:
```tex
Teilbild~(b) zeigt die laufende Summe, also die
Entropie selbst. Sie steigt im Bereich des Kristalls stetig an, macht beim Schmelzen eine Stufe und
steigt im Bereich der Flüssigkeit wieder an.
```
Reason: "steigt durch den Kristall an" renders "climbs through the crystal"; apposition plus relative clause trail.

**F93** · Where: ch04_04.tex:182–183 · Severity: should-fix · Pattern: B
Now:
```tex
und vergleichen Sie sie mit dem Wert, der mit
den Messungen veröffentlicht wurde, \SI{\val{s44-hep-Spaper}}{\joule\per\kelvin\per\mole}.
```
Proposed:
```tex
und vergleichen Sie sie mit dem Wert
\SI{\val{s44-hep-Spaper}}{\joule\per\kelvin\per\mole}, der mit den Messungen veröffentlicht wurde.
```
Reason: the value names "dem Wert" and belongs directly after it (§3c).

**F94** · Where: ch04_04.tex:232–233 · Severity: should-fix · Pattern: B
Now:
```tex
\SI{\val{s44-hep-S20paper}}{\joule\per\kelvin\per\mole} ergibt,
\SI{\val{s44-hep-debye-diff}}{\joule\per\kelvin\per\mole} mehr als das reine $T^3$-Gesetz, weil
```
Proposed:
```tex
\SI{\val{s44-hep-S20paper}}{\joule\per\kelvin\per\mole} ergibt. Das sind
\SI{\val{s44-hep-debye-diff}}{\joule\per\kelvin\per\mole} mehr als beim reinen $T^3$-Gesetz, weil
```
Reason: two values side by side after the verb (§3a) and a trailing comparison with a "weil … als dass" clause.

**F95** · Where: ch04_04.tex:264 · Severity: should-fix · Pattern: B
Now:
```tex
$S_\mathrm{m}^\circ$, die absolute molare Entropie im Standardzustand aus
```
Proposed:
```tex
$S_\mathrm{m}^\circ$. Das ist die absolute molare Entropie im Standardzustand aus
```
Reason: the defining apposition and a further qualifier ("fast immer bei …") trail the term.

**F96** · Where: ch04_04.tex:319–320 · Severity: suggestion · Pattern: B
Now:
```tex
zu $n$-Octan um \SI{\val{s44-octane-heptane-diff}}{\joule\per\kelvin\per\mole}, mit einer
$\mathrm{CH_2}$-Gruppe mehr und einer Bindung mehr, um die sich die Kette verdrehen kann.
```
Proposed:
```tex
zu $n$-Octan um \SI{\val{s44-octane-heptane-diff}}{\joule\per\kelvin\per\mole}; $n$-Octan hat eine
$\mathrm{CH_2}$-Gruppe mehr und eine Bindung mehr, um die sich die Kette verdrehen kann.
```
Reason: ", mit einer … mehr" trails without a verb.

**F97** · Where: ch04_04.tex:361–363 · Severity: suggestion · Pattern: E
Now:
```tex
1932 zeigten die Messungen der
Wärmekapazität von festem Kohlenstoffmonoxid durch Clayton und Giauque eine Nullpunktsentropie etwa
dieser Größe.
```
Proposed:
```tex
1932 zeigten die Wärmekapazitätsmessungen von
Clayton und Giauque an festem Kohlenstoffmonoxid eine Nullpunktsentropie etwa
dieser Größe.
```
Reason: "durch Clayton und Giauque" after "Kohlenstoffmonoxid" reads as if the authors acted on the substance.

**F98** · Where: ch04_04.tex:383–384 · Severity: should-fix · Pattern: A
Now:
```tex
hinzugefügten Molekül wächst, alle von nahezu gleicher Energie, und 1935 schätzte Linus Pauling ihre
Zahl ab
```
Proposed:
```tex
hinzugefügten Molekül wächst; alle diese Anordnungen haben nahezu dieselbe Energie. 1935 schätzte Linus
Pauling ihre Zahl ab
```
Reason: a verbless ", alle von …" tail and an ", und" with a new subject and date in one 45-word sentence.

**F99** · Where: ch04_04.tex:393–394 · Severity: should-fix · Pattern: C
Now:
```tex
und zählen die Anordnungen der Wasserstoffatome, die die beiden Eisregeln
zulassen, wobei wir allen dieselbe Energie zuschreiben.
```
Proposed:
```tex
und zählen die Anordnungen der Wasserstoffatome, die nach den beiden
Eisregeln zulässig sind; allen schreiben wir dieselbe Energie zu.
```
Reason: "die die" with two plurals: the arrangements could admit the rules or the reverse.

**F100** · Where: ch04_04.tex:432–434 · Severity: should-fix · Pattern: A
Now:
```tex
\SI{\val{s44-ice-iapws}}{\joule\per\kelvin\per\mole}, \val{s44-ice-diff-pct}\,\% über
Paulings Abschätzung, und dieser verfeinerte Wert ist der, den der internationale Standard für die
Eigenschaften von Eis übernommen hat.
```
Proposed:
```tex
\SI{\val{s44-ice-iapws}}{\joule\per\kelvin\per\mole}, also \val{s44-ice-diff-pct}\,\% über
Paulings Abschätzung. Diesen verfeinerten Wert hat der internationale Standard für die
Eigenschaften von Eis übernommen.
```
Reason: two values side by side (§3a), then ", und … ist der, den der …".

**F101** · Where: ch04_04.tex:466–470 · Severity: should-fix · Pattern: B
Now:
```tex
Ihre Standardreaktionsentropie beträgt
\SI{\val{s44-rx-cco2}}{\joule\per\kelvin\per\mole}, eine kleine Differenz zwischen der großen Entropie
des Kohlenstoffdioxids, \SI{\val{s44-S-co2}}{\joule\per\kelvin\per\mole}, und der fast gleich großen
Summe der Entropien von Sauerstoff, \SI{\val{s44-S-o2}}{\joule\per\kelvin\per\mole}, und Graphit,
\SI{\val{s44-tab-graphite}}{\joule\per\kelvin\per\mole}.
```
Proposed:
```tex
Ihre Standardreaktionsentropie von
\SI{\val{s44-rx-cco2}}{\joule\per\kelvin\per\mole} ist eine kleine Differenz zwischen der großen Entropie
des Kohlenstoffdioxids (\SI{\val{s44-S-co2}}{\joule\per\kelvin\per\mole}) und der fast gleich großen
Summe der Entropien von Sauerstoff (\SI{\val{s44-S-o2}}{\joule\per\kelvin\per\mole}) und Graphit
(\SI{\val{s44-tab-graphite}}{\joule\per\kelvin\per\mole}).
```
Reason: four comma appositions in a row; "von Sauerstoff, X, und Graphit, Y" reads as a list of four items.

**F102** · Where: ch04_04.tex:477–479 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Reaktion, die Gas verbraucht, hat fast immer eine negative Standardreaktionsentropie, eine, die Gas
freisetzt, eine positive, und eine Reaktion, die die Gasmenge unverändert lässt, wie die Verbrennung
von Graphit, meist eine kleine mit beliebigem Vorzeichen.
```
Proposed:
```tex
Eine Reaktion, die Gas verbraucht, hat fast immer eine negative Standardreaktionsentropie, eine
Reaktion, die Gas freisetzt, eine positive. Bleibt die Gasmenge unverändert, wie bei der Verbrennung
von Graphit, so ist die Standardreaktionsentropie meist klein, mit beliebigem Vorzeichen.
```
Reason: gapped "eine, die …, eine positive" and "die die Gasmenge" (subject or object) in one sentence.

**F103** · Where: ch04_04.tex:483 · Severity: suggestion · Pattern: B
Now:
```tex
Mol Gas zwei, $\Delta\nu_\mathrm{g}=-2$, und die Entropie sollte sinken.
```
Proposed:
```tex
Mol Gas zwei ($\Delta\nu_\mathrm{g}=-2$), und die Entropie sollte sinken.
```
Reason: the formula is an aside to the count and reads as a separate clause between commas.

**F104** · Where: ch04_04.tex:496–497 · Severity: suggestion · Pattern: C
Now:
```tex
\SI{\val{s44-pstd}}{\bar}), derselbe Sprung, um den Wasserdampf in Tabelle~\ref{tab-ch04-thl-entropies}
die Flüssigkeit übertrifft.
```
Proposed:
```tex
\SI{\val{s44-pstd}}{\bar}), also derselbe Sprung, um den in Tabelle~\ref{tab-ch04-thl-entropies} der
Wasserdampf die Flüssigkeit übertrifft.
```
Reason: "Wasserdampf" without article and "die Flüssigkeit" can each be read as subject; the article fixes it.

**F105** · Where: ch04_04.tex:530 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s44-tx-nh3}}{\joule\per\kelvin\per\mole} bei \SI{\val{s44-tx-T}}{\kelvin}, eine Änderung um
```
Proposed:
```tex
\SI{\val{s44-tx-nh3}}{\joule\per\kelvin\per\mole} bei \SI{\val{s44-tx-T}}{\kelvin}, also um
```
Reason: ", eine Änderung um" repeats "ändert sich" as a trailing apposition.

**F106** · Where: ch04_04.tex:542–543 · Severity: suggestion · Pattern: C
Now:
```tex
Das überwiegt die \SI{\val{s44-qe-nh3-mag}}{\joule\per\kelvin\per\mole}, die die reagierenden Gase
verlieren, und
```
Proposed:
```tex
Das überwiegt den Entropieverlust der reagierenden Gase von
\SI{\val{s44-qe-nh3-mag}}{\joule\per\kelvin\per\mole}, und
```
Reason: "die die" with two plurals (subject or object).

### ch04_01_practice.tex

**F107** · Where: ch04_01_practice.tex:26–29 · Severity: should-fix · Pattern: E
Now:
```tex
Berechnen Sie mit der Standardverbrennungsenthalpie der Glucose,
$\Delta_\mathrm{c}H^\circ=\SI{\val{s41-e4-dH}}{\kilo\joule\per\mole}$, die Sie als unabhängig von der
Temperatur annehmen, die Entropieänderung der Umgebung (a) pro Mol Glucose und (b) pro Gramm, mit
einer molaren Masse von \SI{\val{s41-e4-M}}{\gram\per\mole}.}
```
Proposed:
```tex
Nehmen Sie die Standardverbrennungsenthalpie der Glucose,
$\Delta_\mathrm{c}H^\circ=\SI{\val{s41-e4-dH}}{\kilo\joule\per\mole}$, als unabhängig von der
Temperatur an, und berechnen Sie die Entropieänderung der Umgebung (a) pro Mol Glucose und (b) pro
Gramm; die molare Masse beträgt \SI{\val{s41-e4-M}}{\gram\per\mole}.}
```
Reason: 25 words of instrument, value and relative clause before the object; the molar mass trails as ", mit …".

### ch04_02_practice.tex

**F108** · Where: ch04_02_practice.tex:37–38 · Severity: suggestion · Pattern: B
Now:
```tex
Schätzen Sie mit der Troutonschen Regel, mit
$\Delta_\mathrm{vap}S=\SI{\val{s42-tr-mean}}{\joule\per\kelvin\per\mole}$, die Verdampfungsenthalpie
```
Proposed:
```tex
Schätzen Sie mit der Troutonschen Regel
($\Delta_\mathrm{vap}S=\SI{\val{s42-tr-mean}}{\joule\per\kelvin\per\mole}$) die Verdampfungsenthalpie
```
Reason: "mit …, mit …" twice.

**F109** · Where: ch04_02_practice.tex:47–48 · Severity: suggestion · Pattern: B
Now:
```tex
Entfaltungsentropie am Mittelpunkt, mit
\SI{\val{s42-e7-cal}}{\joule} pro Kalorie.
```
Proposed:
```tex
Entfaltungsentropie am Mittelpunkt; eine Kalorie entspricht
\SI{\val{s42-e7-cal}}{\joule}.
```
Reason: the conversion factor trails as ", mit …".

**F110** · Where: ch04_02_practice.tex:74–75 · Severity: should-fix · Pattern: B
Now:
```tex
(b) Wiederholen Sie die Rechnung mit der Wärmekapazität bei \SI{\val{s42-p3-Ti}}{\kelvin},
\SI{\val{s42-p3-cp300}}{\joule\per\kelvin\per\mole}, konstant gehalten, und erklären Sie
```
Proposed:
```tex
(b) Wiederholen Sie die Rechnung, wobei Sie die Wärmekapazität bei \SI{\val{s42-p3-Ti}}{\kelvin}
(\SI{\val{s42-p3-cp300}}{\joule\per\kelvin\per\mole}) konstant halten, und erklären Sie
```
Reason: two values side by side (§3a: temperature, then heat capacity) and the participle "konstant gehalten" trails.

### ch04_04_practice.tex

**F111** · Where: ch04_04_practice.tex:43–44 · Severity: suggestion · Pattern: B
Now:
```tex
Kohlenstoffmonoxid bei \SI{\val{s44-T}}{\kelvin}, \SI{\val{s44-e6-Sco}}{\joule\per\kelvin\per\mole},
würden einer kalorimetrischen Messung fehlen, die die Nullpunktsentropie außer Acht lässt?}
```
Proposed:
```tex
Kohlenstoffmonoxid bei \SI{\val{s44-T}}{\kelvin} (\SI{\val{s44-e6-Sco}}{\joule\per\kelvin\per\mole})
würden einer kalorimetrischen Messung fehlen, wenn diese die Nullpunktsentropie außer Acht lässt?}
```
Reason: two values side by side (§3a), and "die die" with two feminine singulars.

**F112** · Where: ch04_04_practice.tex:60–61 · Severity: should-fix · Pattern: B
Now:
```tex
Sie Ihr Ergebnis mit dem Wert, der mit den Messungen veröffentlicht wurde,
\SI{\val{s44-hep-Spaper}}{\joule\per\kelvin\per\mole}, und mit den Summen
```
Proposed:
```tex
Sie Ihr Ergebnis mit dem Wert \SI{\val{s44-hep-Spaper}}{\joule\per\kelvin\per\mole}, der mit den
Messungen veröffentlicht wurde, und mit den Summen
```
Reason: the value names "dem Wert" and belongs directly after it (§3c); same fix as F93.

**F113** · Where: ch04_04_practice.tex:69 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s44-T}}{\kelvin}, \SI{\val{s44-p1-S298}}{\joule\per\kelvin\per\mole}, den Wert von
```
Proposed:
```tex
\SI{\val{s44-T}}{\kelvin} (\SI{\val{s44-p1-S298}}{\joule\per\kelvin\per\mole}) den Wert von
```
Reason: two values side by side (§3a) read as a list.

### ch04_01_solutions.tex

**F114** · Where: ch04_01_solutions.tex:68 · Severity: suggestion · Pattern: F
Now:
```tex
gesättigt ist; solange das so ist, übersteigt
```
Proposed:
```tex
gesättigt ist; so lange übersteigt
```
Reason: "solange … solange" in consecutive clauses.

**F115** · Where: ch04_01_solutions.tex:84–85 · Severity: should-fix · Pattern: B
Now:
```tex
und ziehen die des Feststoffs ab,
\SI{\val{s41-e7-kcl}}{\kilo\joule\per\mole}, so ergibt sich
```
Proposed:
```tex
und ziehen die des Feststoffs
(\SI{\val{s41-e7-kcl}}{\kilo\joule\per\mole}) ab, so ergibt sich
```
Reason: the value stands after the verb particle "ab", away from its noun (§3c, P4).

### ch04_03_solutions.tex

**F116** · Where: ch04_03_solutions.tex:25–26 · Severity: suggestion · Pattern: B
Now:
```tex
erhält die Küche die entzogene Wärme plus die Arbeit,
\SI{\val{s43-e3-qh}}{\kilo\joule}.}
```
Proposed:
```tex
erhält die Küche die entzogene Wärme plus die Arbeit, zusammen
\SI{\val{s43-e3-qh}}{\kilo\joule}.}
```
Reason: the bare value after "die Arbeit" reads as the work alone.

**F117** · Where: ch04_03_solutions.tex:89–90 · Severity: suggestion · Pattern: E
Now:
```tex
weil die Brennstoffwärme der Kraftwerksflotte der
Brennwert ist, der
```
Proposed:
```tex
weil die Brennstoffwärme der Kraftwerksflotte als
Brennwert angegeben ist, der
```
Reason: "der Kraftwerksflotte der Brennwert" sets genitive and nominative side by side; the reader stumbles.

### ch04_04_solutions.tex

**F118** · Where: ch04_04_solutions.tex:56–57 · Severity: should-fix · Pattern: B
Now:
```tex
der molaren Standardentropie, der Betrag, um den eine kalorimetrische
Entropie nach dem dritten Hauptsatz, die einen idealen Kristall voraussetzt, zu niedrig ausfiele.}
```
Proposed:
```tex
der molaren Standardentropie. Um diesen Betrag fiele eine kalorimetrische
Entropie nach dem dritten Hauptsatz, die einen idealen Kristall voraussetzt, zu niedrig aus.}
```
Reason: ", der Betrag, um den …, die …" trailing apposition with two relative clauses.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 8 | 15 | 23 |
| B trailing appositions, formulas or values misplaced (§3c) | 29 | 19 | 48 |
| C nested relatives, participle chains, ambiguous pronouns | 12 | 6 | 18 |
| D calques | 2 | 6 | 8 |
| E English information order | 5 | 9 | 14 |
| F same stem or word twice | 0 | 6 | 6 |
| G nominal style | 0 | 1 | 1 |
| **Total** | **56** | **62** | **118** |

Paragraphs: 249 units (blank-line prose blocks of the opener and the four sections, including captions and boxes,
and each practice item and solution counted once; counted by script). 50 contain at least one should-fix:
**20.1 %**. With suggestions, 96 units (38.6 %) carry a flag. By file, the should-fix units sit in 4.1 (10), 4.2 (10),
4.3 (13) and 4.4 (12); the practice items and solutions have one each in four of their eight files.

Not flagged on purpose: short "die die" relatives whose verb number settles the reading ("die Entropie, die die beiden
Reservoire austauschen"), the book's "wir"/"Sie" register, locked terms, the comma lists of values in worked examples
and solutions (they follow the English layout of the computation), and the many sentences I would merely phrase
differently.

Notes for the fixer: F11 adds "Nun ist" and F73 adds "etwa", "Zum einen", "Zum anderen" as connectives the English
carries by word order; F96 writes "$n$-Octan" as subject (a name, no number). Every other proposal only reorders,
splits or replaces words; no statement, condition, sign or number changes (checked against `book/src/ch04_*.tex`).

## Verdict

Chapter 4 is correct, terminologically clean German, but to a German professor of physical chemistry about one
paragraph in five still reads like a careful translation. The dominant fault, as in Chapter 10, is the English
trailing apposition: values, formulas and definitions hung after the verb with ", die …", ", eine …" (41 % of the
flags), followed by long ", und" chains in the argumentative prose of 4.1 and 4.3. Distinctive to this chapter are a
dozen pronouns and "die die" relatives that can point to two nouns or be read as subject or object (F6, F25, F50, F54,
F59, F78, F99, F102); the derivations, the worked examples and most solutions read naturally.

## For OS

1. F79 (ch04_03.tex:440, "Beide Grenzen wachsen unbegrenzt"): the locked phrase for "grow without bound" is "wachsen
   über alle Grenzen" (termbase G), which here would read "Beide Grenzen wachsen über alle Grenzen". I propose "Beide
   Obergrenzen werden beliebig groß"; the alternative within the term base is "Beide Schranken wachsen über alle
   Grenzen". Meaning is not in doubt, only which wording you prefer.
