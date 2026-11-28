# Fluency flags, Chapter 5 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `CLAUDE.md`, `translations/de/agents/checker_fluency_de.md`, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/spec/termbase_de_book.md` (sections A, B,
  F, G, H, I; the kinetics, quantum and spectroscopy rows skimmed by heading), `translations/de/checks/ch10/fluency_sample_os.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch05_opener.tex`,
  `ch05_01.tex` … `ch05_04.tex`, `ch05_01_practice.tex` … `ch05_04_practice.tex`, `ch05_01_solutions.tex` …
  `ch05_04_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\term`, `\label` and number is kept; no number is typed. Flags never overlap, so they can be applied in any order.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses and participle chains; (D) calques; (E) English information order;
  (F) the same stem twice; (G) nominal style.
- Pronoun rule (OS, 2026-11-24): no rewrite introduces a relative or personal pronoun that can point to two nouns or
  be read as subject and object. Where the obvious rewrite would have done so, a passive or a repeated noun is used
  (F15, F21, F38, F91).

## Flags

### ch05_opener.tex

**F1** · Where: ch05_opener.tex:8–9 · Severity: suggestion · Pattern: D
Now:
```tex
Außerdem macht das Kapitel aus gemessenen Drücken, Volumina und Temperaturen
Energie und Entropie und aus Daten realer Gase Fugazitäten.}%
```
Proposed:
```tex
Außerdem berechnet das Kapitel aus gemessenen Drücken, Volumina und Temperaturen
Energie und Entropie und aus Daten realer Gase Fugazitäten.}%
```
Reason: "macht aus … Energie" renders "turns … into"; German computes one quantity from another.


### ch05_01.tex

**F2** · Where: ch05_01.tex:6 · Severity: suggestion · Pattern: A
Now:
```tex
ablaufen, wenn sie die freie Enthalpie $G=H-TS$ senkt, und die Abnahme $-\Delta G$ ist die größte
```
Proposed:
```tex
ablaufen, wenn sie die freie Enthalpie $G=H-TS$ senkt. Die Abnahme $-\Delta G$ ist die größte
```
Reason: two separate statements of the key idea; after the "wenn" clause the ", und" chain makes the reader look for a second condition.

**F3** · Where: ch05_01.tex:27–28 · Severity: suggestion · Pattern: B
Now:
```tex
In der Chemie ist die Umgebung meist
groß, ein Labor oder ein Wasserbad,
```
Proposed:
```tex
In der Chemie ist die Umgebung meist
groß: ein Labor oder ein Wasserbad,
```
Reason: the examples trail the predicate as an English apposition; a colon marks them as examples.

**F4** · Where: ch05_01.tex:59–60 · Severity: should-fix · Pattern: B
Now:
```tex
denn dann wird der zweite Hauptsatz zu einer Bedingung an eine einzige Eigenschaft des Systems, eine,
die sich tabellieren lässt.
```
Proposed:
```tex
denn dann wird der zweite Hauptsatz zu einer Bedingung an eine einzige tabellierbare Eigenschaft
des Systems.
```
Reason: ", eine, die …" is the English "one that tables can list"; German puts the attribute before the noun.

**F5** · Where: ch05_01.tex:86–87 · Severity: should-fix · Pattern: A
Now:
```tex
Wärme bei konstantem Druck; das Subtrahieren von $TS$ tauscht auf dieselbe Weise die Entropie gegen
die Temperatur, und Mathematiker nennen einen solchen Schritt eine \term{Legendre-Transformation}.
```
Proposed:
```tex
Wärme bei konstantem Druck. Das Subtrahieren von $TS$ tauscht auf dieselbe Weise die Entropie gegen
die Temperatur; Mathematiker nennen einen solchen Schritt eine \term{Legendre-Transformation}.
```
Reason: a sentence of about 60 words with three main clauses; the new idea (the Legendre transform) gets its own start.

**F6** · Where: ch05_01.tex:90–91 · Severity: suggestion · Pattern: A
Now:
```tex
eingeführte freie Enthalpie zu fester Temperatur und festem Druck, und
Abschnitt~\ref{sec-ch05-maxwell} fasst dies mit den natürlichen Variablen jeder Funktion genauer.
```
Proposed:
```tex
eingeführte freie Enthalpie zu fester Temperatur und festem Druck.
Abschnitt~\ref{sec-ch05-maxwell} präzisiert dies mit den natürlichen Variablen jeder Funktion.
```
Reason: ", und Abschnitt … fasst dies genauer" chains a forward reference onto a comparison; "fasst genauer" renders "makes precise".

**F7** · Where: ch05_01.tex:125–127 · Severity: should-fix · Pattern: B
Now:
```tex
\SI{\val{s51-ig-A}}{\kilo\joule}, und das Gas gibt sie vollständig als Arbeit ab, so viel, wie
$\Delta A=-\SI{\val{s51-ig-A}}{\kilo\joule}$ höchstens zulässt, ohne dass sich seine innere Energie
überhaupt ändert.
```
Proposed:
```tex
\SI{\val{s51-ig-A}}{\kilo\joule}, und das Gas gibt sie vollständig als Arbeit ab, ohne dass sich seine
innere Energie überhaupt ändert. Mehr lässt
$\Delta A=-\SI{\val{s51-ig-A}}{\kilo\joule}$ nicht zu.
```
Reason: the trailing ", so viel, wie … zulässt, ohne dass …" stacks two appended clauses after the verb.

**F8** · Where: ch05_01.tex:128 · Severity: suggestion · Pattern: A
Now:
```tex
$\Delta A$, verrichtet aber überhaupt keine Arbeit, und die Arbeit, die es hätte verrichten können,
```
Proposed:
```tex
$\Delta A$, verrichtet aber überhaupt keine Arbeit. Die Arbeit, die es hätte verrichten können,
```
Reason: the consequence (lost work becomes entropy) reads better as its own sentence.

**F9** · Where: ch05_01.tex:166–168 · Severity: should-fix · Pattern: B
Now:
```tex
Für eine Reaktion, die die Stoffmenge an Gas ändert, gilt
$\Delta_\mathrm{r}G-\Delta_\mathrm{r}A=\Delta\nu_\mathrm{g}RT$, nach demselben Argument, das zu
Gl.~\ref{eq-ch03-trn-hu} führte, und bei \SI{\val{s51-T}}{\kelvin} trägt jedes gebildete Mol Gas
```
Proposed:
```tex
Für eine Reaktion, die die Stoffmenge an Gas ändert, gilt nach demselben Argument, das zu
Gl.~\ref{eq-ch03-trn-hu} führte, $\Delta_\mathrm{r}G-\Delta_\mathrm{r}A=\Delta\nu_\mathrm{g}RT$.
Bei \SI{\val{s51-T}}{\kelvin} trägt jedes gebildete Mol Gas
```
Reason: "nach demselben Argument" trails the formula as in English; German puts the justification before the result and ends the sentence there.

**F10** · Where: ch05_01.tex:183–185 · Severity: should-fix · Pattern: B
Now:
```tex
System selbst. Eine Reaktion, die Wärme freisetzt, erhöht die Entropie ihrer Umgebung, eine, die aus
Feststoffen oder Flüssigkeiten Gas bildet, meist ihre eigene, und $\Delta G$ wägt beides bei der
Temperatur der Zustandsänderung gegeneinander ab.
```
Proposed:
```tex
System selbst. Eine Reaktion, die Wärme freisetzt, erhöht die Entropie ihrer Umgebung; bildet eine
Reaktion aus Feststoffen oder Flüssigkeiten Gas, so erhöht sie meist ihre eigene. $\Delta G$ wägt
beides bei der Temperatur der Zustandsänderung gegeneinander ab.
```
Reason: the English ellipsis ", eine, die …, meist ihre eigene" leaves the verb out; the reader has to reconstruct it.

**F11** · Where: ch05_01.tex:201–203 · Severity: should-fix · Pattern: B
Now:
```tex
Wir nennen
sie die \term{Nicht-Volumenarbeit} $w_\mathrm{nvol}$, die am System verrichtete Arbeit außer der
Volumenarbeit, sodass die gesamte Arbeit bei konstantem Druck $w=-p\Delta V+w_\mathrm{nvol}$ beträgt.
```
Proposed:
```tex
Wir nennen
sie die \term{Nicht-Volumenarbeit} $w_\mathrm{nvol}$; gemeint ist die am System verrichtete Arbeit
außer der Volumenarbeit. Die gesamte Arbeit bei konstantem Druck beträgt damit
$w=-p\Delta V+w_\mathrm{nvol}$.
```
Reason: definition as trailing apposition plus a "sodass" tail; the formula for the total work ends up before a lone "beträgt".

**F12** · Where: ch05_01.tex:213–214 · Severity: suggestion · Pattern: E
Now:
```tex
um eine
Zustandsänderung mit $\Delta G>0$ zu erzwingen, die nicht von selbst ablaufen kann.
```
Proposed:
```tex
um eine
Zustandsänderung zu erzwingen, die wegen $\Delta G>0$ nicht von selbst ablaufen kann.
```
Reason: the relative clause is cut off from "Zustandsänderung" by "zu erzwingen"; with the condition inside the clause it stays at its noun.

**F13** · Where: ch05_01.tex:215–218 · Severity: should-fix · Pattern: B
Now:
```tex
Ozon bildet sich aus
Sauerstoff, $3\,\mathrm{O_2(g)}\rightarrow2\,\mathrm{O_3(g)}$, und die \term{freie
Standardreaktionsenthalpie} dieser Umwandlung, ihr $\Delta G$ pro Mol Formelumsatz mit jedem Stoff
rein und in seinem Standardzustand, beträgt
```
Proposed:
```tex
Ozon bildet sich aus
Sauerstoff nach $3\,\mathrm{O_2(g)}\rightarrow2\,\mathrm{O_3(g)}$. Die \term{freie
Standardreaktionsenthalpie} dieser Umwandlung ist ihr $\Delta G$ pro Mol Formelumsatz, wenn jeder
Stoff rein und in seinem Standardzustand vorliegt; sie beträgt
```
Reason: the defining apposition ("ihr ΔG … mit jedem Stoff rein …") sits between subject and verb; "mit jedem Stoff rein" is an English absolute construction.

**F14** · Where: ch05_01.tex:271–273 · Severity: should-fix · Pattern: B
Now:
```tex
ob die größte Arbeit,
$-\Delta G$, hinter der Wärme zurückbleibt, die dieselbe Reaktion in einer Flamme freisetzt,
$-\Delta H$, oder sie übertrifft.
```
Proposed:
```tex
ob die größte Arbeit
$-\Delta G$ hinter der Wärme $-\Delta H$ zurückbleibt, die dieselbe Reaktion in einer Flamme
freisetzt, oder größer ist als diese.
```
Reason: P4 pattern: "$-\Delta H$" stands after the relative clause instead of after "Wärme"; "oder sie übertrifft" has two possible referents.

**F15** · Where: ch05_01.tex:280–281 · Severity: should-fix · Pattern: B
Now:
```tex
Entropieterm \SI{\val{s51-gl-TS}}{\kilo\joule\per\mole} bei, Wärme, die eine reversible Umsetzung aus
der Umgebung aufnimmt, und $\Delta_\mathrm{c}G^\circ$ beträgt
```
Proposed:
```tex
Entropieterm \SI{\val{s51-gl-TS}}{\kilo\joule\per\mole} bei; diese Wärme wird bei einer reversiblen
Umsetzung aus der Umgebung aufgenommen. Damit beträgt $\Delta_\mathrm{c}G^\circ$
```
Reason: ", Wärme, die …" is a trailing apposition after the verb particle; the passive avoids the subject/object ambiguity of "die Wärme … eine Umsetzung".

**F16** · Where: ch05_01.tex:307–308 · Severity: should-fix · Pattern: B
Now:
```tex
Im Folgenden nehmen wir $\Delta H$ und $\Delta S$ als temperaturunabhängig an,
eine Näherung, deren Reichweite Abschnitt~\ref{sec-ch05-gtp} prüft;
```
Proposed:
```tex
Im Folgenden nehmen wir $\Delta H$ und $\Delta S$ als temperaturunabhängig an;
wie weit diese Näherung trägt, prüft Abschnitt~\ref{sec-ch05-gtp}.
```
Reason: ", eine Näherung, deren …" is the English trailing apposition ("an approximation whose …").

**F17** · Where: ch05_01.tex:310 · Severity: should-fix · Pattern: B
Now:
```tex
Fälle mit zwei Reaktionspaaren auf, jedes Paar eine Reaktion und ihre Umkehrung.
```
Proposed:
```tex
Fälle mit zwei Reaktionspaaren auf; jedes Paar besteht aus einer Reaktion und ihrer Umkehrung.
```
Reason: the verbless absolute phrase ("each pair a reaction and its reverse") is English syntax.

**F18** · Where: ch05_01.tex:312–314 · Severity: suggestion · Pattern: B
Now:
```tex
Der Zerfall von Ozon zu Sauerstoff ist eine solche Reaktion, mit
$\Delta_\mathrm{r}G^\circ=-\SI{\val{s51-oz-G-m}}{\kilo\joule\per\mole}$ bei
\SI{\val{s51-T}}{\kelvin}.
```
Proposed:
```tex
Der Zerfall von Ozon zu Sauerstoff ist eine solche Reaktion; bei \SI{\val{s51-T}}{\kelvin} ist
$\Delta_\mathrm{r}G^\circ=-\SI{\val{s51-oz-G-m}}{\kilo\joule\per\mole}$.
```
Reason: the value trails after the predicate with ", mit"; as its own clause it carries the number.

**F19** · Where: ch05_01.tex:359–360 · Severity: suggestion · Pattern: A
Now:
```tex
denn Schmelzen und Sieden nehmen Wärme auf und erhöhen die Entropie, und
Gl.~\ref{eq-ch05-gib-cross} schätzt
```
Proposed:
```tex
denn Schmelzen und Sieden nehmen Wärme auf und erhöhen die Entropie;
Gl.~\ref{eq-ch05-gib-cross} schätzt
```
Reason: after a "denn" clause the ", und" reads as a second reason; the estimate is a consequence.

**F20** · Where: ch05_01.tex:379 · Severity: should-fix · Pattern: B
Now:
```tex
\term{freie Standardbildungsenthalpie} einer Verbindung, $\Delta_\mathrm{f}G^\circ$, ist die
```
Proposed:
```tex
\term{freie Standardbildungsenthalpie} $\Delta_\mathrm{f}G^\circ$ einer Verbindung ist die
```
Reason: §3c: the symbol belongs right after the noun it names, not after "Verbindung" (OS's "dem Umfang 2πr eines Rings").

**F21** · Where: ch05_01.tex:384–385 · Severity: should-fix · Pattern: B
Now:
```tex
$\Delta_\mathrm{f}S^\circ$, der molaren Standardentropie der Verbindung abzüglich derer ihrer
Elemente, jede mit ihrer Stoffmenge in der Bildungsreaktion multipliziert.
```
Proposed:
```tex
$\Delta_\mathrm{f}S^\circ$. Die Bildungsentropie ist die molare Standardentropie der Verbindung
abzüglich derer ihrer Elemente, jede mit ihrer Stoffmenge in der Bildungsreaktion multipliziert.
```
Reason: a defining apposition with a further absolute phrase trails the sentence; the definition gets its own sentence (noun repeated, no pronoun).

**F22** · Where: ch05_01.tex:395–396 · Severity: should-fix · Pattern: C
Now:
```tex
\caption{Die meisten Verbindungen liegen in der freien Enthalpie unter ihren Elementen, einige, die
  dennoch beständig sind, wie Stickstoffmonoxid, Benzol und Diamant, darüber.
```
Proposed:
```tex
\caption{Die meisten Verbindungen liegen in der freien Enthalpie unter ihren Elementen; einige,
  etwa Stickstoffmonoxid, Benzol und Diamant, liegen darüber und sind dennoch beständig.
```
Reason: the elliptic second clause ends in a lone "darüber" after a relative clause and an example list; the reader has to search for the verb.

**F23** · Where: ch05_01.tex:434 · Severity: suggestion · Pattern: A
Now:
```tex
halbes Mol Sauerstoff ein ganzes Mol Gas ergibt, und sein $\Delta_\mathrm{f}G^\circ$ von
```
Proposed:
```tex
halbes Mol Sauerstoff ein ganzes Mol Gas ergibt; sein $\Delta_\mathrm{f}G^\circ$ von
```
Reason: after the "weil" clause ", und sein …" first reads as a second reason.

**F24** · Where: ch05_01.tex:451 · Severity: suggestion · Pattern: A
Now:
```tex
in der Gleichung gewichtet, und das Umkehren einer Gleichung kehrt das Vorzeichen von
```
Proposed:
```tex
in der Gleichung gewichtet. Das Umkehren einer Gleichung kehrt das Vorzeichen von
```
Reason: a second rule joined by ", und" after an absolute phrase; two sentences read more easily.

**F25** · Where: ch05_01.tex:467–468 · Severity: suggestion · Pattern: B
Now:
```tex
Calciumcarbonat Kohlenstoffdioxid abgibt,
$\mathrm{CaCO_3(s)}\rightarrow\mathrm{CaO(s)}+\mathrm{CO_2(g)}$. In
```
Proposed:
```tex
Calciumcarbonat Kohlenstoffdioxid abgibt
($\mathrm{CaCO_3(s)}\rightarrow\mathrm{CaO(s)}+\mathrm{CO_2(g)}$). In
```
Reason: the reaction equation trails after the verb as an apposition; in parentheses it reads as the formula of what was just said.

**F26** · Where: ch05_01.tex:503–505 · Severity: should-fix · Pattern: B
Now:
```tex
\SI{\val{s51-ex-Tc}}{\celsius}, der Temperatur, die \ref{chl-ch04-thl-lime} aus der Gesamtentropie
fand; die freie Enthalpie erledigt diese Buchführung in einer einzigen Funktion, und oberhalb dieser
Temperatur ist die Zersetzung begünstigt.
```
Proposed:
```tex
\SI{\val{s51-ex-Tc}}{\celsius}. Das ist die Temperatur, die \ref{chl-ch04-thl-lime} aus der
Gesamtentropie fand; die freie Enthalpie erledigt diese Buchführung in einer einzigen Funktion.
Oberhalb dieser Temperatur ist die Zersetzung begünstigt.
```
Reason: trailing apposition after a value, then two more clauses; the sentence runs to about 60 words.

**F27** · Where: ch05_01.tex:546–550 · Severity: should-fix · Pattern: E
Now:
```tex
Flüssiges Methanol, mit
$\Delta_\mathrm{f}G^\circ=\SI{\val{s51-tab-meoh-G}}{\kilo\joule\per\mole}$ aus seiner
Bildungsenthalpie und Entropie, verbrennt zu Kohlenstoffdioxid und flüssigem Wasser mit
$\Delta_\mathrm{c}H^\circ=\SI{\val{s51-mo-H}}{\kilo\joule\per\mole}$ und
$\Delta_\mathrm{c}G^\circ=\SI{\val{s51-mo-G}}{\kilo\joule\per\mole}$.
```
Proposed:
```tex
Für flüssiges Methanol
ergibt sich aus seiner Bildungsenthalpie und Entropie
$\Delta_\mathrm{f}G^\circ=\SI{\val{s51-tab-meoh-G}}{\kilo\joule\per\mole}$. Seine Verbrennung zu
Kohlenstoffdioxid und flüssigem Wasser hat
$\Delta_\mathrm{c}H^\circ=\SI{\val{s51-mo-H}}{\kilo\joule\per\mole}$ und
$\Delta_\mathrm{c}G^\circ=\SI{\val{s51-mo-G}}{\kilo\joule\per\mole}$.
```
Reason: "flüssigem Wasser mit ΔcH° … und ΔcG°" attaches the combustion values to the water; the inserted "mit … aus …" splits subject and verb.

**F28** · Where: ch05_01.tex:553–554 · Severity: should-fix · Pattern: B
Now:
```tex
Die Wärme, die abgehen muss,
$-T\Delta_\mathrm{c}S^\circ=\SI{\val{s51-mo-TS}}{\kilo\joule\per\mole}$, ist daher
```
Proposed:
```tex
Die Wärme
$-T\Delta_\mathrm{c}S^\circ=\SI{\val{s51-mo-TS}}{\kilo\joule\per\mole}$, die abgehen muss, ist daher
```
Reason: §3c: the formula belongs at "Wärme", not after the relative clause.


### ch05_01_practice.tex

**F29** · Where: ch05_01_practice.tex:46–47 · Severity: suggestion · Pattern: B
Now:
```tex
Oxidation von Glucose, mit $\Delta_\mathrm{c}G^\circ=-\SI{\val{s51-gl-G}}{\kilo\joule\per\mole}$ und
$M=\SI{\val{s51-gl-M}}{\gram\per\mole}$.
```
Proposed:
```tex
Oxidation von Glucose ($\Delta_\mathrm{c}G^\circ=-\SI{\val{s51-gl-G}}{\kilo\joule\per\mole}$,
$M=\SI{\val{s51-gl-M}}{\gram\per\mole}$).
```
Reason: data trailing with ", mit" after the sentence; in parentheses they sit at "Glucose".


### ch05_01_solutions.tex

**F30** · Where: ch05_01_solutions.tex:59–62 · Severity: suggestion · Pattern: C
Now:
```tex
Umschlagtemperatur begünstigt, die bei
$T=\SI{\val{s51-e3-Hk}}{\joule\per\mole}$
${}/(\SI{\val{s51-e3-S}}{\joule\per\kelvin\per\mole})$
${}=\SI{\val{s51-e3-T}}{\kelvin}$ liegt.
```
Proposed:
```tex
Umschlagtemperatur begünstigt. Diese liegt bei
$T=\SI{\val{s51-e3-Hk}}{\joule\per\mole}$
${}/(\SI{\val{s51-e3-S}}{\joule\per\kelvin\per\mole})$
${}=\SI{\val{s51-e3-T}}{\kelvin}$.
```
Reason: "die" after "begünstigt" can point to "Verdampfung" or "Umschlagtemperatur"; the calculation then spans three lines before "liegt".

**F31** · Where: ch05_01_solutions.tex:106–109 · Severity: should-fix · Pattern: B
Now:
```tex
denn die Verbrennungsentropie von Methan,
$-\SI{\val{s51-e6-S}}{\joule\per\kelvin\per\mole}$, ist betragsmäßig größer als die der
Wasserstoffzelle, $-\SI{\val{s51-fc-S}}{\joule\per\kelvin\per\mole}$. Die Wärme, die abgehen muss,
$-T\Delta_\mathrm{c}S^\circ=\SI{\val{s51-e6-TS}}{\kilo\joule\per\mole}$, ist vielmehr
```
Proposed:
```tex
denn die Verbrennungsentropie von Methan ist mit
$-\SI{\val{s51-e6-S}}{\joule\per\kelvin\per\mole}$ betragsmäßig größer als die der
Wasserstoffzelle mit $-\SI{\val{s51-fc-S}}{\joule\per\kelvin\per\mole}$. Die Wärme
$-T\Delta_\mathrm{c}S^\circ=\SI{\val{s51-e6-TS}}{\kilo\joule\per\mole}$, die abgehen muss, ist vielmehr
```
Reason: three comma-enclosed values in two sentences; the last one stands after the relative clause instead of at "Wärme" (§3c).

**F32** · Where: ch05_01_solutions.tex:125–127 · Severity: should-fix · Pattern: A
Now:
```tex
(b) Beide Reaktionen haben ein positives $\Delta_\mathrm{r}H^\circ$, wegen der Bildungsenthalpien der
Oxide, und ein positives $\Delta_\mathrm{r}S^\circ$, weil sich drei Mol Gas bilden, und nach
Gl.~\ref{eq-ch05-gib-cross} liegt
```
Proposed:
```tex
(b) Beide Reaktionen haben wegen der Bildungsenthalpien der Oxide ein positives
$\Delta_\mathrm{r}H^\circ$ und, weil sich drei Mol Gas bilden, ein positives $\Delta_\mathrm{r}S^\circ$.
Nach Gl.~\ref{eq-ch05-gib-cross} liegt
```
Reason: the trailing "wegen …" and a second ", und" chain; the reader loses which "und" joins what.


### ch05_02.tex

**F33** · Where: ch05_02.tex:9–11 · Severity: should-fix · Pattern: E
Now:
```tex
legt die Art, wie sich
die Dichte mit Temperatur und Druck ändert, die Steigung der inneren Energie gegen das Volumen bei
konstanter Temperatur fest, nämlich \SI{\val{s52-w-pi}}{\bar}.
```
Proposed:
```tex
folgt aus der Temperatur- und
Druckabhängigkeit der Dichte die Steigung der inneren Energie gegen das Volumen bei konstanter
Temperatur: \SI{\val{s52-w-pi}}{\bar}.
```
Reason: "die Art, wie …" renders "the way"; the verb bracket "legt … fest" spans 25 words, and the value trails with "nämlich".

**F34** · Where: ch05_02.tex:33–34 · Severity: suggestion · Pattern: B
Now:
```tex
Sie verbindet den ersten Hauptsatz, über
$\mathrm{d}U$, mit dem zweiten, über $T\,\mathrm{d}S$, und jedes
```
Proposed:
```tex
Sie verbindet den ersten Hauptsatz (über
$\mathrm{d}U$) mit dem zweiten (über $T\,\mathrm{d}S$), und jedes
```
Reason: the English comma insertions ", über dU," break the "verbindet … mit" frame; parentheses keep it readable.

**F35** · Where: ch05_02.tex:43–46 · Severity: should-fix · Pattern: E
Now:
```tex
Auf einem irreversiblen Weg lässt die Clausius-Ungleichung von
Abschnitt~\ref{sec-ch04-carnot}, $\mathrm{d}S\geq\dbar q/T_\mathrm{Umg}$ mit der Temperatur
$T_\mathrm{Umg}$ der Umgebung, $\dbar q$ hinter $T\,\mathrm{d}S$ zurückbleiben, wie bei der
Expansion ins Vakuum unten.
```
Proposed:
```tex
Nach der Clausius-Ungleichung von
Abschnitt~\ref{sec-ch04-carnot}, $\mathrm{d}S\geq\dbar q/T_\mathrm{Umg}$ mit der Temperatur
$T_\mathrm{Umg}$ der Umgebung, kann $\dbar q$ auf einem irreversiblen Weg hinter $T\,\mathrm{d}S$
zurückbleiben, wie bei der Expansion ins Vakuum unten.
```
Reason: "lässt … zurückbleiben" spans a formula apposition, and "der Umgebung, $\dbar q$" puts two symbols side by side; the rewrite keeps "can fall short" as permission.

**F36** · Where: ch05_02.tex:67–69 · Severity: suggestion · Pattern: E
Now:
```tex
Die zweite besagt, dass bei einer reversiblen adiabatischen Expansion,
bei der keine Wärme fließt und die Entropie deshalb konstant bleibt
(Abschnitt~\ref{sec-ch04-entropy}), die Energie für jede gewonnene Volumeneinheit um $p$ sinkt;
```
Proposed:
```tex
Die zweite besagt: Bei einer reversiblen adiabatischen Expansion,
bei der keine Wärme fließt und die Entropie deshalb konstant bleibt
(Abschnitt~\ref{sec-ch04-entropy}), sinkt die Energie für jede gewonnene Volumeneinheit um $p$;
```
Reason: in the "dass" clause the subject comes only after a 20-word insertion and the verb at the very end.

**F37** · Where: ch05_02.tex:106–107 · Severity: suggestion · Pattern: A
Now:
```tex
konstant zu halten, und die anderen drei Energiefunktionen tauschen sie, oder
das Volumen, gegen eine Variable
```
Proposed:
```tex
konstant zu halten. Die anderen drei Energiefunktionen tauschen sie oder
das Volumen gegen eine Variable
```
Reason: ", oder das Volumen," is English comma punctuation; with the chain split, the sentence reads straight.

**F38** · Where: ch05_02.tex:131–132 · Severity: should-fix · Pattern: B
Now:
```tex
Die von $G$ sind $T$ und $p$, die beiden, die ein
Chemiker am leichtesten einstellt, mit einem Thermostaten und einem zur Atmosphäre offenen Gefäß.
```
Proposed:
```tex
Die von $G$ sind $T$ und $p$; diese beiden stellt ein
Chemiker mit einem Thermostaten und einem zur Atmosphäre offenen Gefäß am leichtesten ein.
```
Reason: ", die beiden, die …" is a trailing apposition, and the instruments trail again with ", mit"; "die beiden, die ein Chemiker" also invites a subject reading.

**F39** · Where: ch05_02.tex:133–135 · Severity: suggestion · Pattern: B
Now:
```tex
so erhalten wir
$(\partial G/\partial p)_T=V$ und $(\partial G/\partial T)_p=-S$, die Steigungen von $G$, die
Abschnitt~\ref{sec-ch05-gtp} nutzt.
```
Proposed:
```tex
so erhalten wir
die Steigungen von $G$, die Abschnitt~\ref{sec-ch05-gtp} nutzt: $(\partial G/\partial p)_T=V$ und
$(\partial G/\partial T)_p=-S$.
```
Reason: the naming apposition trails the two formulas; named first, the formulas close the sentence.

**F40** · Where: ch05_02.tex:157–158 · Severity: suggestion · Pattern: D
Now:
```tex
der Test auf Exaktheit, bekannt als Eulersches
Kriterium
```
Proposed:
```tex
der Test auf Exaktheit; er heißt Eulersches
Kriterium
```
Reason: ", bekannt als" renders "known as"; German names it with a verb.

**F41** · Where: ch05_02.tex:205–208 · Severity: suggestion · Pattern: G
Now:
```tex
ideales Gas ist $(\partial p/\partial T)_V=nR/V$, und die Integration von
$\mathrm{d}S=(nR/V)\,\mathrm{d}V$ bei konstanter Temperatur, mit
$\int\mathrm{d}V/V=\ln(V_\mathrm{f}/V_\mathrm{i})$ aus dem Mathe-Hinweis in
Abschnitt~\ref{sec-ch04-entropy}, ergibt wieder
```
Proposed:
```tex
ideales Gas ist $(\partial p/\partial T)_V=nR/V$. Integrieren wir
$\mathrm{d}S=(nR/V)\,\mathrm{d}V$ bei konstanter Temperatur mit
$\int\mathrm{d}V/V=\ln(V_\mathrm{f}/V_\mathrm{i})$ aus dem Mathe-Hinweis in
Abschnitt~\ref{sec-ch04-entropy}, so erhalten wir wieder
```
Reason: "die Integration von … ergibt" carries a three-line nominal subject; the book elsewhere uses "wir" and a verb.

**F42** · Where: ch05_02.tex:258–259 · Severity: suggestion · Pattern: A
Now:
```tex
weil die Moleküle weniger Raum haben, sich zu bewegen, und wenn harte
Kugeln enger zusammengedrängt werden, speichern sie keine Energie.
```
Proposed:
```tex
weil die Moleküle weniger Raum haben, sich zu bewegen. Werden harte
Kugeln enger zusammengedrängt, so speichern sie keine Energie.
```
Reason: ", und wenn …" after the "weil" clause first reads as part of the reason.

**F43** · Where: ch05_02.tex:277–279 · Severity: suggestion · Pattern: E
Now:
```tex
Für Stickstoff bei
\SI{\val{s52-iso-T}}{\kelvin}, auf \SI{\val{s52-iso-n2-rho}}{\mole\per\litre} komprimiert, wo sein
Druck \SI{\val{s52-iso-n2-p}}{\bar} beträgt, steigt der gemessene Druck bei konstantem Volumen um
```
Proposed:
```tex
Stickstoff bei
\SI{\val{s52-iso-T}}{\kelvin}, auf \SI{\val{s52-iso-n2-rho}}{\mole\per\litre} komprimiert, hat einen
Druck von \SI{\val{s52-iso-n2-p}}{\bar}; bei konstantem Volumen steigt dieser gemessene Druck um
```
Reason: "wo sein Druck … beträgt" renders "where its pressure is"; three conditions pile up before the main verb.

**F44** · Where: ch05_02.tex:283–284 · Severity: should-fix · Pattern: B
Now:
```tex
aus dem $a$ von Tabelle~\ref{tab-ch01-vdw-critical}, ein
Unterschied von \val{s52-iso-n2-pct}\,\%.
```
Proposed:
```tex
aus dem $a$ von Tabelle~\ref{tab-ch01-vdw-critical}; der
Unterschied beträgt \val{s52-iso-n2-pct}\,\%.
```
Reason: ", ein Unterschied von …" is a verbless trailing apposition after a long comparison.

**F45** · Where: ch05_02.tex:308–310 · Severity: suggestion · Pattern: B
Now:
```tex
vervollständigt auch den Ausdruck für die Differenz der
Wärmekapazitäten aus Abschnitt~\ref{sec-ch02-dependence}, $C_p-C_V=\alpha V(p+\pi_T)$
(Gl.~\ref{eq-ch02-dep-cpcv}).
```
Proposed:
```tex
vervollständigt auch den Ausdruck $C_p-C_V=\alpha V(p+\pi_T)$
für die Differenz der Wärmekapazitäten aus Abschnitt~\ref{sec-ch02-dependence}
(Gl.~\ref{eq-ch02-dep-cpcv}).
```
Reason: §3c: the formula names "Ausdruck" but stands after a section reference.

**F46** · Where: ch05_02.tex:350 · Severity: suggestion · Pattern: B
Now:
```tex
pro bar, etwas weniger als sein molares Volumen
```
Proposed:
```tex
pro bar; das ist etwas weniger als sein molares Volumen
```
Reason: verbless comparison trailing after the result.

**F47** · Where: ch05_02.tex:362–363 · Severity: should-fix · Pattern: E
Now:
```tex
Mit dieser Gleichung sagen eine Wärmekapazität und ein Ausdehnungskoeffizient, beide gemessen, ohne
dass irgendetwas gedrosselt wird, die Temperaturänderung eines gedrosselten Gases voraus.
```
Proposed:
```tex
Mit dieser Gleichung lässt sich die Temperaturänderung eines gedrosselten Gases aus einer
Wärmekapazität und einem Ausdehnungskoeffizienten vorhersagen, die beide gemessen werden, ohne dass
irgendetwas gedrosselt wird.
```
Reason: "sagen … voraus" spans a participle and a "dass" clause; the object arrives after 20 words.

**F48** · Where: ch05_02.tex:365 · Severity: suggestion · Pattern: A
Now:
```tex
Gas es täte, und ein ideales Gas mit $T\alpha=1$ kühlt sich weder ab noch erwärmt es sich.
```
Proposed:
```tex
Gas es täte. Ein ideales Gas mit $T\alpha=1$ kühlt sich weder ab, noch erwärmt es sich.
```
Reason: the ideal-gas case is a separate statement; "weder … noch" with two main clauses takes a comma.

**F49** · Where: ch05_02.tex:371 · Severity: suggestion · Pattern: E
Now:
```tex
verlässt es also um etwa
```
Proposed:
```tex
verlässt das Ventil also um etwa
```
Reason: "Wasser … verlässt es" makes the reader check whether "es" is the water or the valve.


### ch05_02_practice.tex

**F50** · Where: ch05_02_practice.tex:5 · Severity: suggestion · Pattern: C
Now:
```tex
\SI{\val{s52-e0-n}}{\mole} Argon, als ideales Gas behandelt, bei \SI{\val{s52-e0-T}}{\kelvin}. Ein
```
Proposed:
```tex
\SI{\val{s52-e0-n}}{\mole} Argon bei \SI{\val{s52-e0-T}}{\kelvin}; behandeln Sie es als ideales Gas. Ein
```
Reason: the participle insertion separates "Argon" from its temperature.

**F51** · Where: ch05_02_practice.tex:37–39 · Severity: should-fix · Pattern: E
Now:
```tex
(a) Berechnen Sie mit Gl.~\ref{eq-ch05-max-mxg}, mit $\alpha=\SI{\val{s52-e5-alpha}}{\per\kelvin}$
und $\Vm=\SI{\val{s52-w-Vm}}{\centi\metre\cubed\per\mole}$, beide als konstant angenommen, die
Änderung ihrer molaren Entropie.
```
Proposed:
```tex
(a) Berechnen Sie mit Gl.~\ref{eq-ch05-max-mxg} die Änderung ihrer molaren Entropie. Nehmen Sie
dabei $\alpha=\SI{\val{s52-e5-alpha}}{\per\kelvin}$ und
$\Vm=\SI{\val{s52-w-Vm}}{\centi\metre\cubed\per\mole}$ als konstant an.
```
Reason: "mit …, mit …, beide …" piles up before the object; the task itself comes last.


### ch05_02_solutions.tex

**F52** · Where: ch05_02_solutions.tex:43–44 · Severity: suggestion · Pattern: B
Now:
```tex
und $V_\mathrm{f}-nb=\SI{\val{s52-e3-Vffree}}{\litre}$, ein Verhältnis von \val{s52-e3-ratio} mit
dem Logarithmus \val{s52-e3-ln}, also ist
```
Proposed:
```tex
und $V_\mathrm{f}-nb=\SI{\val{s52-e3-Vffree}}{\litre}$; ihr Verhältnis \val{s52-e3-ratio} hat
den Logarithmus \val{s52-e3-ln}, also ist
```
Reason: verbless trailing apposition after a formula.

**F53** · Where: ch05_02_solutions.tex:89–90 · Severity: suggestion · Pattern: B
Now:
```tex
ist \val{s52-e6-alpha-ratio}-mal so groß wie der von Wasser, und er geht quadratisch ein, ein Faktor
\val{s52-e6-alpha2-ratio};
```
Proposed:
```tex
ist \val{s52-e6-alpha-ratio}-mal so groß wie der von Wasser und geht quadratisch ein, was einen
Faktor \val{s52-e6-alpha2-ratio} ergibt;
```
Reason: ", ein Faktor …" trails as a verbless apposition.

**F54** · Where: ch05_02_solutions.tex:115 · Severity: suggestion · Pattern: B
Now:
```tex
Volumen ist daher bei jedem Volumen dieselbe, gleich ihrem Wert im Grenzfall des idealen Gases,
```
Proposed:
```tex
Volumen ist daher bei jedem Volumen dieselbe wie im Grenzfall des idealen Gases,
```
Reason: ", gleich ihrem Wert …" is a trailing apposition; "dieselbe wie" says it directly.


### ch05_03.tex

**F55** · Where: ch05_03.tex:12–13 · Severity: suggestion · Pattern: C
Now:
```tex
Zwei
Eigenschaften, die jeder Stoff hat, seine Entropie und sein Volumen, legen fest,
```
Proposed:
```tex
Zwei
Eigenschaften jedes Stoffes, seine Entropie und sein Volumen, legen fest,
```
Reason: relative clause plus apposition before the verb; the genitive is shorter.

**F56** · Where: ch05_03.tex:16 · Severity: suggestion · Pattern: A
Now:
```tex
dagegen um Joule, und dieselbe Überlegung überträgt
```
Proposed:
```tex
dagegen um Joule. Dieselbe Überlegung überträgt
```
Reason: the application to reactors is a new point, not part of the comparison.

**F57** · Where: ch05_03.tex:55–57 · Severity: suggestion · Pattern: C
Now:
```tex
Bei \SI{\val{s53-p0}}{\bar}
ist die Steigung für Stickstoff, als ideales Gas behandelt, sein molares Volumen,
$\Vm=\SI{\val{s53-Vm-id-L}}{\litre\per\mole}$, sodass
```
Proposed:
```tex
Behandeln wir Stickstoff als ideales
Gas, so ist seine Steigung bei \SI{\val{s53-p0}}{\bar} das molare Volumen
$\Vm=\SI{\val{s53-Vm-id-L}}{\litre\per\mole}$, sodass
```
Reason: participle insertion and a comma-enclosed formula; the assumption reads better as a condition.

**F58** · Where: ch05_03.tex:80–83 · Severity: should-fix · Pattern: B
Now:
```tex
Eine
Erwärmung um ein Kelvin fügt über den ersten Faktor $S_\mathrm{m}$ hinzu und über den zweiten
$T(\partial S_\mathrm{m}/\partial T)_p$ ${}=C_{p,\mathrm{m}}$ (Abschnitt~\ref{sec-ch04-entropy});
zusammen fügen sie \SI{\val{s53-mc-TS}}{\joule\per\mole} hinzu.
```
Proposed:
```tex
Eine
Erwärmung um ein Kelvin erhöht $TS_\mathrm{m}$ über den ersten Faktor um $S_\mathrm{m}$ und über den
zweiten um $T(\partial S_\mathrm{m}/\partial T)_p$ ${}=C_{p,\mathrm{m}}$
(Abschnitt~\ref{sec-ch04-entropy}); zusammen sind das \SI{\val{s53-mc-TS}}{\joule\per\mole}.
```
Reason: "fügt … hinzu und über den zweiten [Formel]" puts the second formula after the verb particle; "hinzufügen" without object renders "adds".

**F59** · Where: ch05_03.tex:116–117 · Severity: suggestion · Pattern: B
Now:
```tex
ändert sich mit der Temperatur, mit der Steigung $-S_\mathrm{m}^\circ$ von Gl.~\ref{eq-ch05-gtp-dgdt},
und ein Gas hat
```
Proposed:
```tex
ändert sich mit der Temperatur, und zwar mit der Steigung $-S_\mathrm{m}^\circ$ von
Gl.~\ref{eq-ch05-gtp-dgdt}; ein Gas hat
```
Reason: "mit der Temperatur, mit der Steigung" reads as two parallel "mit" phrases; the second trails as an apposition.

**F60** · Where: ch05_03.tex:139–140 · Severity: should-fix · Pattern: B
Now:
```tex
$-\infty$, eine Tatsache, mit der Abschnitt~\ref{sec-ch05-fugacity} entscheidet, wohin ein Gas
strömt.
```
Proposed:
```tex
$-\infty$. Mit dieser Tatsache entscheidet Abschnitt~\ref{sec-ch05-fugacity}, wohin ein Gas
strömt.
```
Reason: ", eine Tatsache, mit der …" is the English trailing apposition ("a fact that").

**F61** · Where: ch05_03.tex:147–149 · Severity: suggestion · Pattern: B
Now:
```tex
für ein ideales Gas,
  $RT\ln(p/p^\circ)$ (durchgezogen), und für flüssiges Wasser mit seinem gemessenen, als konstant
  angenommenen molaren Volumen, $\Vm(p-p^\circ)$ (gestrichelt).}
```
Proposed:
```tex
für ein ideales Gas
  ($RT\ln(p/p^\circ)$, durchgezogen) und für flüssiges Wasser mit seinem gemessenen, als konstant
  angenommenen molaren Volumen ($\Vm(p-p^\circ)$, gestrichelt).}
```
Reason: comma-enclosed formulas after "Gas" and "Volumen" read as further list items; in parentheses they stay with their curve.

**F62** · Where: ch05_03.tex:161–162 · Severity: should-fix · Pattern: E
Now:
```tex
Die beiden Steigungen dieses Abschnitts passen im Ergebnis für das ideale Gas,
Gl.~\ref{eq-ch05-gtp-ideal}, zusammen.
```
Proposed:
```tex
In Gl.~\ref{eq-ch05-gtp-ideal}, dem Ergebnis für das ideale Gas, passen die beiden Steigungen
dieses Abschnitts zusammen.
```
Reason: "passen im Ergebnis … zusammen" first reads as the idiom "im Ergebnis" (all in all), and "zusammen" comes after an equation reference.

**F63** · Where: ch05_03.tex:173–174 · Severity: suggestion · Pattern: B
Now:
```tex
indem er anstelle von $p$ einen effektiven Druck
einsetzt, die Fugazität.
```
Proposed:
```tex
indem er anstelle von $p$ einen effektiven Druck,
die Fugazität, einsetzt.
```
Reason: the name trails after the verb (OS's ", die Rydberg-Konstante" pattern).

**F64** · Where: ch05_03.tex:217–218 · Severity: suggestion · Pattern: B
Now:
```tex
(Tabelle~\ref{tab-ch05-gib-table}), der
Zahl, mit der dieser Abschnitt begann.
```
Proposed:
```tex
(Tabelle~\ref{tab-ch05-gib-table});
mit dieser Zahl begann der Abschnitt.
```
Reason: dative apposition ", der Zahl, …" after a value and a table reference.

**F65** · Where: ch05_03.tex:222–223 · Severity: suggestion · Pattern: B
Now:
```tex
senkt Druck die freie Enthalpie jeder Zustandsänderung, die das Volumen verkleinert, mit einer
Steigung gleich der Volumenänderung,
```
Proposed:
```tex
senkt Druck die freie Enthalpie jeder Zustandsänderung, die das Volumen verkleinert; die Steigung
ist gleich der Volumenänderung,
```
Reason: ", mit einer Steigung gleich …" trails the relative clause and seems to belong to "verkleinert".

**F66** · Where: ch05_03.tex:234 · Severity: suggestion · Pattern: B
Now:
```tex
ist, etwa \val{s53-di-p-bar}~bar, weil ein Kilojoule
```
Proposed:
```tex
ist. Das sind etwa \val{s53-di-p-bar}~bar, weil ein Kilojoule
```
Reason: the conversion trails after the closing verb of a clause that spanned a displayed equation.

**F67** · Where: ch05_03.tex:238–239 · Severity: suggestion · Pattern: A
Now:
```tex
verschiebt den Druck um einige hundert bar, und dass beide Feststoffe bei solchen Drücken als
inkompressibel behandelt werden, ist ein weiterer Grund, nicht mehr Stellen anzugeben.
```
Proposed:
```tex
verschiebt den Druck um einige hundert bar. Ein weiterer Grund, nicht mehr Stellen anzugeben, ist,
dass beide Feststoffe bei solchen Drücken als inkompressibel behandelt werden.
```
Reason: ", und dass …" opens a subject clause inside a chain; the reader expects a second "dass" object.

**F68** · Where: ch05_03.tex:298–300 · Severity: suggestion · Pattern: E
Now:
```tex
So gelesen macht die Gleichung aus
freien Enthalpien, die bei mehreren Temperaturen bekannt sind, etwa aus der Spannung einer
elektrochemischen Zelle, eine Reaktionsenthalpie ohne Kalorimeter.
```
Proposed:
```tex
So gelesen liefert die Gleichung eine
Reaktionsenthalpie ohne Kalorimeter, und zwar aus freien Enthalpien, die bei mehreren Temperaturen
bekannt sind, etwa aus der Spannung einer elektrochemischen Zelle.
```
Reason: "macht aus … eine Reaktionsenthalpie" renders "turns into"; the result arrives after two insertions.

**F69** · Where: ch05_03.tex:300–302 · Severity: should-fix · Pattern: C
Now:
```tex
Umgekehrt gelesen überträgt eine
kalorimetrische Reaktionsenthalpie eine bei einer Temperatur bekannte freie Enthalpie ohne jede
Entropiedaten auf andere Temperaturen.
```
Proposed:
```tex
Umgekehrt gelesen überträgt die
Gleichung mit einer kalorimetrischen Reaktionsenthalpie eine freie Enthalpie, die bei einer
Temperatur bekannt ist, ohne jede Entropiedaten auf andere Temperaturen.
```
Reason: two feminine indefinite noun phrases in a row ("eine … Reaktionsenthalpie eine … freie Enthalpie") leave subject and object open; the participle chain adds to it.

**F70** · Where: ch05_03.tex:306–307 · Severity: should-fix · Pattern: B
Now:
```tex
(Abschnitt~\ref{sec-ch05-gibbs}), die Größe,
die bei einer spontanen Zustandsänderung positiv sein muss
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch05-gibbs}). Diese
Größe muss bei einer spontanen Zustandsänderung positiv sein
```
Reason: ", die Größe, die …" is a trailing apposition after a section reference.

**F71** · Where: ch05_03.tex:308–309 · Severity: should-fix · Pattern: B
Now:
```tex
Sie hat zwei Teile, die Entropieänderung der reagierenden Stoffe, $\Delta_\mathrm{r}S$, und die der
Umgebung, $-\Delta_\mathrm{r}H/T$, die die Wärme aufnimmt.
```
Proposed:
```tex
Sie hat zwei Teile: die Entropieänderung $\Delta_\mathrm{r}S$ der reagierenden Stoffe und die
Entropieänderung $-\Delta_\mathrm{r}H/T$ der Umgebung, die die Wärme aufnimmt.
```
Reason: §3c: each symbol after its own noun; "die der Umgebung, $-\Delta_\mathrm{r}H/T$, die die" stacks three "die".

**F72** · Where: ch05_03.tex:310–311 · Severity: suggestion · Pattern: F
Now:
```tex
und die Änderung der Wärme selbst ändert
$-\Delta_\mathrm{r}H/T$ um $-\Delta_\mathrm{r}C_p/T$, genau den entgegengesetzten Betrag.
```
Proposed:
```tex
und weil sich die Wärme selbst ändert,
verschiebt sich $-\Delta_\mathrm{r}H/T$ um $-\Delta_\mathrm{r}C_p/T$, also genau um den entgegengesetzten Betrag.
```
Reason: "die Änderung … ändert" uses the same stem twice; the trailing amount needs "um".

**F73** · Where: ch05_03.tex:312–314 · Severity: should-fix · Pattern: B
Now:
```tex
weniger Entropie wert ist, eine Änderung um
$\Delta_\mathrm{r}H/T^2$ pro Kelvin, und das ist Gl.~\ref{eq-ch05-gtp-ghr} mit umgekehrtem
Vorzeichen.
```
Proposed:
```tex
weniger Entropie wert ist. Das ergibt eine Änderung um
$\Delta_\mathrm{r}H/T^2$ pro Kelvin, also Gl.~\ref{eq-ch05-gtp-ghr} mit umgekehrtem
Vorzeichen.
```
Reason: ", eine Änderung um …" trails the "dass" clause and is then chained with ", und das ist".

**F74** · Where: ch05_03.tex:335–339 · Severity: should-fix · Pattern: C
Now:
```tex
Wir zerlegen diesen Ausdruck in einen konstanten Teil,
$\Delta_\mathrm{r}H^\circ(T_1)-\Delta_\mathrm{r}C_p^\circ T_1$, der sich wie zuvor integrieren lässt,
und den Teil $\Delta_\mathrm{r}C_p^\circ T$, der, durch $T^2$ geteilt, $\Delta_\mathrm{r}C_p^\circ/T$
übrig lässt und nach der Regel des Mathe-Hinweises zu $\mathrm{d}p/p$ das Integral
$\Delta_\mathrm{r}C_p^\circ\ln(T_2/T_1)$ ergibt.
```
Proposed:
```tex
Wir zerlegen diesen Ausdruck in einen konstanten Teil
$\Delta_\mathrm{r}H^\circ(T_1)-\Delta_\mathrm{r}C_p^\circ T_1$, der sich wie zuvor integrieren lässt,
und den Teil $\Delta_\mathrm{r}C_p^\circ T$. Durch $T^2$ geteilt, wird dieser Teil zu
$\Delta_\mathrm{r}C_p^\circ/T$, und das Integral davon ist nach der Regel des Mathe-Hinweises zu
$\mathrm{d}p/p$ gleich $\Delta_\mathrm{r}C_p^\circ\ln(T_2/T_1)$.
```
Reason: "der, durch $T^2$ geteilt, …" nests a participle inside a relative clause inside a 60-word sentence.

**F75** · Where: ch05_03.tex:371–373 · Severity: should-fix · Pattern: B
Now:
```tex
Bestimmen Sie $\Delta_\mathrm{r}G^\circ$ bei der Temperatur
des Reaktors, dessen $\Delta_\mathrm{r}H^\circ$ Beispiel~\ref{ex-ch03-cal-ammonia} ermittelt hat,
\SI{\val{s53-k-TR}}{\kelvin}, zuerst
```
Proposed:
```tex
Bestimmen Sie $\Delta_\mathrm{r}G^\circ$ bei der Reaktortemperatur
\SI{\val{s53-k-TR}}{\kelvin}, für die Beispiel~\ref{ex-ch03-cal-ammonia} den Wert von
$\Delta_\mathrm{r}H^\circ$ ermittelt hat, zuerst
```
Reason: P4 pattern: the temperature value stands after the relative clause; "des Reaktors, dessen ΔrH°" also ties the reaction enthalpy to the reactor.

**F76** · Where: ch05_03.tex:414–415 · Severity: suggestion · Pattern: B
Now:
```tex
Abschätzung mit konstanter Enthalpie, \SI{-\val{s53-k-400c}}{\kilo\joule\per\mole}, vom tabellierten
Wert, \SI{-\val{s53-k-400tab}}{\kilo\joule\per\mole}, nur um
```
Proposed:
```tex
Abschätzung mit konstanter Enthalpie (\SI{-\val{s53-k-400c}}{\kilo\joule\per\mole}) vom tabellierten
Wert (\SI{-\val{s53-k-400tab}}{\kilo\joule\per\mole}) nur um
```
Reason: three values in one clause separated only by commas; parentheses show which belongs to which noun.


### ch05_03_practice.tex

**F77** · Where: ch05_03_practice.tex:15 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s53-p0}}{\bar} auf \SI{\val{s53-e2-p}}{\bar} komprimiert, einen Druck der Tiefsee.
```
Proposed:
```tex
\SI{\val{s53-p0}}{\bar} auf \SI{\val{s53-e2-p}}{\bar}, einen Druck der Tiefsee, komprimiert.
```
Reason: the accusative apposition trails after the verb, away from the value it names.

**F78** · Where: ch05_03_practice.tex:46–51 · Severity: should-fix · Pattern: E
Now:
```tex
Im Text ergibt sich, dass Graphit und Diamant bei etwa
\SI{\val{s53-di-p-GPa}}{\giga\pascal} und \SI{\val{s53-T0}}{\kelvin} gleiche freie Enthalpien haben,
aus $\Delta_\mathrm{f}H^\circ(\mathrm{Diamant})=\SI{\val{s53-di-dH}}{\kilo\joule\per\mole}$, den
molaren Entropien \SI{\val{s53-di-Sdi}}{\joule\per\kelvin\per\mole} (Diamant) und
\SI{\val{s53-di-Sgr}}{\joule\per\kelvin\per\mole} (Graphit) und
$\Delta\Vm=\SI{-\val{s53-di-dV}}{\cubic\centi\metre\per\mole}$.
```
Proposed:
```tex
Im Text ergibt sich aus
$\Delta_\mathrm{f}H^\circ(\mathrm{Diamant})=\SI{\val{s53-di-dH}}{\kilo\joule\per\mole}$, den
molaren Entropien \SI{\val{s53-di-Sdi}}{\joule\per\kelvin\per\mole} (Diamant) und
\SI{\val{s53-di-Sgr}}{\joule\per\kelvin\per\mole} (Graphit) und
$\Delta\Vm=\SI{-\val{s53-di-dV}}{\cubic\centi\metre\per\mole}$, dass Graphit und Diamant bei etwa
\SI{\val{s53-di-p-GPa}}{\giga\pascal} und \SI{\val{s53-T0}}{\kelvin} gleiche freie Enthalpien haben.
```
Reason: "ergibt sich, dass …, aus …" detaches the sources from "ergibt sich" by a whole clause; the inputs trail after the conclusion.

**F79** · Where: ch05_03_practice.tex:52–53 · Severity: suggestion · Pattern: D
Now:
```tex
gerundet, sie kann also überall im Abstand von bis zu
\SI{\val{s53-p1-uH}}{\kilo\joule\per\mole} vom angegebenen Wert liegen.
```
Proposed:
```tex
gerundet; der wahre Wert kann also um bis zu
\SI{\val{s53-p1-uH}}{\kilo\joule\per\mole} vom angegebenen abweichen.
```
Reason: "überall im Abstand von bis zu" renders "anywhere within".

**F80** · Where: ch05_03_practice.tex:63–66 · Severity: should-fix · Pattern: B
Now:
```tex
(b) Verwenden Sie Gl.~\ref{eq-ch05-gtp-ghcp} mit den molaren Wärmekapazitäten bei
\SI{\val{s53-T0}}{\kelvin}, \SI{\val{s53-p2-cpw}}{\joule\per\kelvin\per\mole} für Wasserdampf,
\SI{\val{s53-p2-cph2}}{\joule\per\kelvin\per\mole} für Wasserstoff und
\SI{\val{s53-p2-cpo2}}{\joule\per\kelvin\per\mole} für Sauerstoff.
```
Proposed:
```tex
(b) Verwenden Sie Gl.~\ref{eq-ch05-gtp-ghcp} mit den molaren Wärmekapazitäten
\SI{\val{s53-p2-cpw}}{\joule\per\kelvin\per\mole} für Wasserdampf,
\SI{\val{s53-p2-cph2}}{\joule\per\kelvin\per\mole} für Wasserstoff und
\SI{\val{s53-p2-cpo2}}{\joule\per\kelvin\per\mole} für Sauerstoff, alle bei \SI{\val{s53-T0}}{\kelvin}.
```
Reason: §3a: "bei 298 K, 33,6 J K⁻¹ mol⁻¹" puts two values side by side with only a comma.


### ch05_03_solutions.tex

**F81** · Where: ch05_03_solutions.tex:70–72 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{-\val{s53-e5-H}}{\kilo\joule\per\mole}$, ein Wert zwischen den tabellierten Werten bei den
beiden Temperaturen, \SI{-\val{s53-e5-H4}}{\kilo\joule\per\mole} und
\SI{-\val{s53-e5-H5}}{\kilo\joule\per\mole}.}
```
Proposed:
```tex
${}=\SI{-\val{s53-e5-H}}{\kilo\joule\per\mole}$. Dieser Wert liegt zwischen den tabellierten Werten
bei den beiden Temperaturen (\SI{-\val{s53-e5-H4}}{\kilo\joule\per\mole} und
\SI{-\val{s53-e5-H5}}{\kilo\joule\per\mole}).}
```
Reason: two stacked trailing appositions after the result.

**F82** · Where: ch05_03_solutions.tex:95–99 · Severity: should-fix · Pattern: B
Now:
```tex
Der
Druck, vor dem Runden \SI{\val{s53-di-p-GPa3}}{\giga\pascal}, ist daher um etwa
\SI{\val{s53-p1-dpq-GPa}}{\giga\pascal} unsicher, einige Einheiten in seiner dritten Stelle, und
\SI{\val{s53-di-p-GPa}}{\giga\pascal} gibt das Ergebnis mit so vielen Stellen an, wie die Daten
tragen.}
```
Proposed:
```tex
Vor dem
Runden beträgt der Druck \SI{\val{s53-di-p-GPa3}}{\giga\pascal}; er ist daher um etwa
\SI{\val{s53-p1-dpq-GPa}}{\giga\pascal} unsicher, also um einige Einheiten in seiner dritten Stelle.
Mit \SI{\val{s53-di-p-GPa}}{\giga\pascal} hat das Ergebnis so viele Stellen, wie die Daten
tragen.}
```
Reason: two comma-enclosed insertions and a chained clause whose subject is a bare number.

**F83** · Where: ch05_03_solutions.tex:122–123 · Severity: should-fix · Pattern: A
Now:
```tex
gegenüber \SI{\val{s53-k-br}}{\kelvin}),
weil $\Delta_\mathrm{r}C_p^\circ$ nur \SI{-\val{s53-p2-dCp}}{\joule\per\kelvin\per\mole} beträgt,
```
Proposed:
```tex
gegenüber \SI{\val{s53-k-br}}{\kelvin}).
Der Grund: $\Delta_\mathrm{r}C_p^\circ$ beträgt nur \SI{-\val{s53-p2-dCp}}{\joule\per\kelvin\per\mole},
```
Reason: "…, obwohl …, weil …" reads as if the "weil" clause explained the "obwohl" clause; the reason gets its own sentence.


### ch05_04.tex

**F84** · Where: ch05_04.tex:8–10 · Severity: should-fix · Pattern: E
Now:
```tex
Kohlenstoffdioxid bei \SI{\val{s54-T}}{\kelvin} und \SI{\val{s54-lead-p}}{\bar} verhält sich, sobald
es auf eine Flüssigkeit oder eine Lösung trifft, wie ein ideales Gas bei nur
\SI{\val{s54-lead-f}}{\bar}, sowohl darin,
```
Proposed:
```tex
Trifft Kohlenstoffdioxid bei \SI{\val{s54-T}}{\kelvin} und \SI{\val{s54-lead-p}}{\bar} auf eine
Flüssigkeit oder eine Lösung, so verhält es sich wie ein ideales Gas bei nur
\SI{\val{s54-lead-f}}{\bar}: sowohl darin,
```
Reason: the condition interrupts "verhält sich … wie", and the "sowohl … als auch" tail trails after the value; the colon announces it.

**F85** · Where: ch05_04.tex:11–12 · Severity: suggestion · Pattern: D
Now:
```tex
und zwei Größen machen diese
Aussage genau.
```
Proposed:
```tex
und zwei Größen präzisieren diese
Aussage.
```
Reason: "machen … genau" renders "make precise".

**F86** · Where: ch05_04.tex:21–22 · Severity: should-fix · Pattern: B
Now:
```tex
Abschnitt~\ref{sec-ch05-maxwell} hat ihre Änderungen für ein geschlossenes System geschrieben,
$\mathrm{d}G=V\,\mathrm{d}p-S\,\mathrm{d}T$, in dem die Stoffmenge fest bleibt.
```
Proposed:
```tex
Für ein geschlossenes System, in dem die Stoffmenge fest bleibt, hat
Abschnitt~\ref{sec-ch05-maxwell} ihre Änderungen als $\mathrm{d}G=V\,\mathrm{d}p-S\,\mathrm{d}T$
geschrieben.
```
Reason: the formula after the verb separates "System" from its relative clause "in dem …".

**F87** · Where: ch05_04.tex:45 · Severity: suggestion · Pattern: B
Now:
```tex
der molaren freien Enthalpie in Abschnitt~\ref{sec-ch05-gtp},
```
Proposed:
```tex
der molaren freien Enthalpie in Abschnitt~\ref{sec-ch05-gtp}:
```
Reason: the two slope formulas trail after a section reference; a colon introduces them.

**F88** · Where: ch05_04.tex:59–60 · Severity: should-fix · Pattern: C
Now:
```tex
Bereichen derselben Temperatur, von denen jeder durch einen Kolben auf seinem eigenen konstanten Druck
gehalten wird und die durch ein enges Ventil verbunden sind.
```
Proposed:
```tex
Bereichen derselben Temperatur, die durch ein enges Ventil verbunden sind. Ein Kolben hält jeden
Bereich auf seinem eigenen konstanten Druck.
```
Reason: two coordinated relative clauses with different pronouns ("von denen jeder … und die …").

**F89** · Where: ch05_04.tex:84–86 · Severity: should-fix · Pattern: E
Now:
```tex
Stickstoff bei \SI{\val{s54-v-p1}}{\bar}
in einem Gefäß und bei \SI{\val{s54-v-p2}}{\bar} in einem anderen, beide bei
\SI{\val{s54-T}}{\kelvin} und als ideal behandelt, unterscheidet sich im chemischen Potential um
```
Proposed:
```tex
Behandeln wir Stickstoff als ideal,
so unterscheidet sich sein chemisches Potential bei \SI{\val{s54-v-p1}}{\bar} in einem Gefäß und bei
\SI{\val{s54-v-p2}}{\bar} in einem anderen, beide bei \SI{\val{s54-T}}{\kelvin}, um
```
Reason: the subject carries three conditions and a participle before the verb (about 20 words).

**F90** · Where: ch05_04.tex:135–137 · Severity: suggestion · Pattern: E
Now:
```tex
Bei jedem solchen Vergleich gilt eine Beziehung, der ein
ideales Gas über sein chemisches Potential gehorcht, auch für das reale Gas, sobald $p$ durch $f$
ersetzt wird.
```
Proposed:
```tex
Jede Beziehung, der ein ideales Gas über sein chemisches Potential
gehorcht, gilt bei einem solchen Vergleich auch für das reale Gas, sobald $p$ durch $f$
ersetzt wird.
```
Reason: "gilt eine Beziehung, der …, auch für" splits the predicate by a relative clause.

**F91** · Where: ch05_04.tex:139–140 · Severity: should-fix · Pattern: C
Now:
```tex
Der Standardzustand eines Gases, den Abschnitt~\ref{sec-ch03-transitions} als das reine Gas bei
$p^\circ$ beschrieben hat, das sich wie ein ideales Gas verhält, lässt sich nun genau angeben.
```
Proposed:
```tex
Abschnitt~\ref{sec-ch03-transitions} hat den Standardzustand eines Gases als das reine Gas bei
$p^\circ$ beschrieben, das sich wie ein ideales Gas verhält. Dieser Zustand lässt sich nun genau
angeben.
```
Reason: nested relative clauses ("den … , das …") before the verb; the noun is repeated instead of a pronoun.

**F92** · Where: ch05_04.tex:159–160 · Severity: suggestion · Pattern: F
Now:
```tex
direkt, über ein Integral über den
Druck.
```
Proposed:
```tex
direkt als Integral über den
Druck.
```
Reason: "über ein Integral über" repeats the preposition.

**F93** · Where: ch05_04.tex:175 · Severity: suggestion · Pattern: A
Now:
```tex
über $\ln p'$; so, wie sie dasteht, ist sie
```
Proposed:
```tex
über $\ln p'$. So, wie sie dasteht, ist sie
```
Reason: the second reading of the integral (an area) is a new point in an already long sentence.

**F94** · Where: ch05_04.tex:293–295 · Severity: should-fix · Pattern: A
Now:
```tex
\ \mathrm{bar^{-1}}$, mit einer vierten
signifikanten Stelle, die für den Vergleich der beiden Wege mitgeführt wird, und
$\ln\varphi=B'p$ ${}=-\val{s54-ex-lnphiB}$.
```
Proposed:
```tex
\ \mathrm{bar^{-1}}$; die vierte
signifikante Stelle wird für den Vergleich der beiden Wege mitgeführt. Damit ist
$\ln\varphi=B'p$ ${}=-\val{s54-ex-lnphiB}$.
```
Reason: after the relative clause ", und $\ln\varphi$ …" reads as a continuation of that clause.

**F95** · Where: ch05_04.tex:334–335 · Severity: suggestion · Pattern: B
Now:
```tex
näher der Druck dem Dampfdruck kommt, der \SI{\val{s54-co2-psat}}{\bar} bei \SI{\val{s54-T}}{\kelvin}
beträgt; dort
```
Proposed:
```tex
näher der Druck dem Dampfdruck von \SI{\val{s54-co2-psat}}{\bar} bei \SI{\val{s54-T}}{\kelvin}
kommt; dort
```
Reason: the value belongs at "Dampfdruck"; the relative clause after "kommt" separates them.

**F96** · Where: ch05_04.tex:354–355 · Severity: suggestion · Pattern: B
Now:
```tex
sie sei ein Korrekturfaktor, der ein reales
Gas dem idealen Gasgesetz gehorchen lässt, ohne eigene Bedeutung.}
```
Proposed:
```tex
sie sei ein Korrekturfaktor ohne eigene
Bedeutung, der ein reales Gas dem idealen Gasgesetz gehorchen lässt.}
```
Reason: ", ohne eigene Bedeutung" trails the relative clause and seems to modify "gehorchen lässt".

**F97** · Where: ch05_04.tex:372–373 · Severity: should-fix · Pattern: B
Now:
```tex
hebt auch sein chemisches Potential über das eines idealen Gases beim selben Druck, um
$RT\ln\varphi=\SI{\val{s54-ip-rtlnphi}}{\kilo\joule\per\mole}$, und seine Fugazität beträgt
```
Proposed:
```tex
hebt auch sein chemisches Potential um
$RT\ln\varphi=\SI{\val{s54-ip-rtlnphi}}{\kilo\joule\per\mole}$ über das eines idealen Gases beim
selben Druck; seine Fugazität beträgt
```
Reason: ", um [Formel]," trails after the comparison as an English afterthought.


### ch05_04_practice.tex

**F98** · Where: ch05_04_practice.tex:13–14 · Severity: suggestion · Pattern: D
Now:
```tex
in Beziehung dazu, wo \SI{\val{s54-T}}{\kelvin} relativ zu seiner
Boyle-Temperatur liegt.}
```
Proposed:
```tex
in Beziehung dazu, ob \SI{\val{s54-T}}{\kelvin} über oder unter seiner
Boyle-Temperatur liegt.}
```
Reason: "wo … relativ zu" renders "the position of … relative to".

**F99** · Where: ch05_04_practice.tex:51–52 · Severity: should-fix · Pattern: B
Now:
```tex
Ein Gas gehorcht $p(\Vm-b)=RT$ mit konstantem $b$, der
Van-der-Waals-Gleichung ohne Anziehung.
```
Proposed:
```tex
Ein Gas gehorcht der
Van-der-Waals-Gleichung ohne Anziehung, $p(\Vm-b)=RT$ mit konstantem $b$.
```
Reason: the trailing apposition stands after "b" and reads as if b were the equation.

**F100** · Where: ch05_04_practice.tex:59–64 · Severity: should-fix · Pattern: E
Now:
```tex
Referenztabellen geben für Kohlenstoffdioxid bei
\SI{\val{s54-T}}{\kelvin} die molare Enthalpie $H_\mathrm{m}=\SI{\val{s54-p3-h0}}{\kilo\joule\per\mole}$
und die molare Entropie $S_\mathrm{m}=\SI{\val{s54-p3-s0}}{\joule\per\kelvin\per\mole}$ bei
\SI{\val{s54-p3-p0}}{\bar} an und $H_\mathrm{m}=\SI{\val{s54-p3-h1}}{\kilo\joule\per\mole}$ und
$S_\mathrm{m}=\SI{\val{s54-p3-s1}}{\joule\per\kelvin\per\mole}$ bei \SI{\val{s54-p3-p}}{\bar}, beide
bezogen auf denselben willkürlichen Nullpunkt.
```
Proposed:
```tex
Referenztabellen geben für Kohlenstoffdioxid bei
\SI{\val{s54-T}}{\kelvin} die molare Enthalpie und die molare Entropie an, beide bezogen auf
denselben willkürlichen Nullpunkt: $H_\mathrm{m}=\SI{\val{s54-p3-h0}}{\kilo\joule\per\mole}$ und
$S_\mathrm{m}=\SI{\val{s54-p3-s0}}{\joule\per\kelvin\per\mole}$ bei \SI{\val{s54-p3-p0}}{\bar} sowie
$H_\mathrm{m}=\SI{\val{s54-p3-h1}}{\kilo\joule\per\mole}$ und
$S_\mathrm{m}=\SI{\val{s54-p3-s1}}{\joule\per\kelvin\per\mole}$ bei \SI{\val{s54-p3-p}}{\bar}.
```
Reason: the verb particle "an" sits in the middle of the data, which continue after it; the shared reference point trails at the end.


### ch05_04_solutions.tex

**F101** · Where: ch05_04_solutions.tex:10–11 · Severity: suggestion · Pattern: E
Now:
```tex
ihr chemisches
Potential liegt also
```
Proposed:
```tex
das chemische
Potential des Stickstoffs dort liegt also
```
Reason: "ihr" points to "Flasche"; the chemical potential belongs to the gas.

**F102** · Where: ch05_04_solutions.tex:44–47 · Severity: suggestion · Pattern: B
Now:
```tex
also wenn $b=a/(RT)$ gilt, bei
$T=a/(Rb)$ ${}=\val{s54-e4-a}/(\val{s54-e4-Rl}\times\val{s54-e4-b})\ \mathrm{K}$
${}=\SI{\val{s54-e4-TB}}{\kelvin}$, der Van-der-Waals-Boyle-Temperatur von
Abschnitt~\ref{sec-ch01-vdw}.
```
Proposed:
```tex
also wenn $b=a/(RT)$ gilt. Das ist bei der Van-der-Waals-Boyle-Temperatur von
Abschnitt~\ref{sec-ch01-vdw} der Fall:
$T=a/(Rb)$ ${}=\val{s54-e4-a}/(\val{s54-e4-Rl}\times\val{s54-e4-b})\ \mathrm{K}$
${}=\SI{\val{s54-e4-TB}}{\kelvin}$.
```
Reason: a chain of "wenn …, also wenn …, bei …" ending in a trailing apposition after the result.

**F103** · Where: ch05_04_solutions.tex:115–116 · Severity: suggestion · Pattern: B
Now:
```tex
ideal, eine halbe Einheit in der
letzten unten mitgeführten Nachkommastelle; das wird hier vernachlässigt.)
```
Proposed:
```tex
ideal; das ist eine halbe Einheit in der
letzten unten mitgeführten Nachkommastelle und wird hier vernachlässigt.)
```
Reason: verbless trailing apposition after "ideal".

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 4 | 12 | 16 |
| B trailing appositions, formulas or values misplaced (§3c) | 28 | 25 | 53 |
| C nested relatives, participle chains | 5 | 4 | 9 |
| D calques | 0 | 5 | 5 |
| E English information order | 10 | 7 | 17 |
| F same stem twice | 0 | 2 | 2 |
| G nominal style | 0 | 1 | 1 |
| **Total** | **47** | **56** | **103** |

By file (should-fix / suggestion): opener 0/1; 5.1 17/10, practice 0/1, solutions 2/1; 5.2 5/12, practice 1/1,
solutions 0/3; 5.3 9/13, practice 2/2, solutions 2/1; 5.4 7/7, practice 2/1, solutions 0/3.

Paragraphs: 210 units (prose blocks of the four sections, separated by blank lines, with boxes, captions and
derivation paragraphs counted as their own blocks; the opener once; each practice item and each solution once;
counted by script). 41 contain at least one should-fix: **19.5 %**. With suggestions, 82 units (39.0 %) carry a
flag.

Not flagged on purpose: short "die die" relatives that read normally ("die die Zustandsänderung liefern kann"),
formulas in apposition directly after their own noun ("die Entropie der Umgebung, $-\Delta H/T$"), appositions that
name a displayed result ("…, das Doppelte der Van-der-Waals-Boyle-Temperatur"), "Gasflasche" and the other terms of
the term base, the book's "wir"/"Sie" register, and many sentences that are merely phrased differently from how I
would phrase them.

## Verdict

Chapter 5 is correct, terminologically clean German that a German professor of physical chemistry follows without
trouble, but in about one paragraph in five it still reads like a careful translation. More than half the flags are
§3c cases: formulas, values and defining appositions trailing after the verb or after the wrong noun (", eine, die
…", ", ein Unterschied von …", "die Wärme, die abgehen muss, $-T\Delta S$"), followed by English information order
in long subjects and in the practice statements. The stiffness clusters in the number-carrying prose of 5.1 and in
the Gibbs–Helmholtz discussion of 5.3; the derivations, the worked examples and most solutions read naturally.

## For OS

1. Legend-style captions, ch05_02.tex:458–463 (Joule–Thomson figure): "offene Kreise, Messwerte, wie sie eine an die
   Messungen angepasste Referenz-Zustandsgleichung wiedergibt; gestrichelte Linie, die Van-der-Waals-Abschätzung …"
   copies the English "open circles, measured; dashed line, …" convention and reads stiffly in German ("Offene
   Kreise: Messwerte …; gestrichelte Linie: …" or full sentences would be usual). Not flagged, because the same
   convention runs through the captions of the whole book; a book-wide decision.

Every proposed rewrite was checked against `book/src/ch05_*.tex`; each keeps all statements, conditions, signs and
numbers. A few rewrites add a connective or a noun that the English carries by word order or context: "Damit" (F15,
F94), "Der Grund:" (F83), "wegen" (F12), "und zwar" (F59, F68), "dabei" (F51), "dort" (F101), "Teil" (F74) and the
explicit product "$TS_\mathrm{m}$" (F58, the English "adds $S_\mathrm{m}$ through the first factor" of that product).
