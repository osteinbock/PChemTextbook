# Fluency flags, Chapter 19 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, version 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`)
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md`, `translations/de/checks/ch10/fluency_sample_os.md` (pronoun rule),
  CLAUDE.md rules 1–3; `translations/de/checks/ch10/fluency_flags.md` as the format model
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch19_opener.tex`,
  `ch19_01.tex` … `ch19_04.tex`, `ch19_01_practice.tex` … `ch19_04_practice.tex`, `ch19_01_solutions.tex` …
  `ch19_04_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script against the files as of this run;
  ten of the thirteen files have CRLF line endings in the working copy, so match after reading in text mode or
  normalizing line endings). The **Where** line numbers were written by the same script. No two **Now** strings
  overlap, so the flags can be applied in any order.
  Every macro, `\val`, `\SI`, `\ref`, `\label`, `\term` and math is kept; no number is typed. No rewrite leaves a
  relative pronoun that can point to two nouns or be read as subject or object (OS, 2026-11-24).
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains and ambiguous relative pronouns; (D) calques;
  (E) English information order; (F) the same stem twice or redundant words; (G) nominal style.

## Flags

### ch19_opener.tex

**F1** · Where: ch19_opener.tex:8–9 · Severity: suggestion · Pattern: E
Now:
```tex
Bindung von $\mathrm{O_2}$ um \SI{\val{s193-dre-o2}}{\pico\metre} kürzer wird, wenn man ein Elektron
entfernt, die von $\mathrm{N_2}$ dagegen länger, und warum Bindungen zwischen verschiedenen Atomen
```
Proposed:
```tex
Bindung von $\mathrm{O_2}$ beim Entfernen eines Elektrons um \SI{\val{s193-dre-o2}}{\pico\metre}
kürzer wird, die von $\mathrm{N_2}$ dagegen länger, und warum Bindungen zwischen verschiedenen Atomen
```
Reason: the elliptical "die von N2 dagegen länger" has to reach back across the wenn-clause to "wird".

### ch19_01.tex

**F2** · Where: ch19_01.tex:10–11 · Severity: should-fix · Pattern: E
Now:
```tex
abzugeben, wie im
Wasserstoffmolekül. Zwei
```
Proposed:
```tex
abzugeben; ein Beispiel ist das
Wasserstoffmolekül. Zwei
```
Reason: "statt sie unter Bildung von Ionen abzugeben, wie im Wasserstoffmolekül" reads as if H2 formed ions.

**F3** · Where: ch19_01.tex:11–12 · Severity: should-fix · Pattern: D
Now:
```tex
halten doch fest zusammen, und eine
Lewis-Formel schreibt den Grund als gemeinsames Elektronenpaar, ohne
```
Proposed:
```tex
halten doch fest zusammen. Eine
Lewis-Formel stellt den Grund als gemeinsames Elektronenpaar dar, ohne
```
Reason: "schreibt den Grund als" renders "writes the reason as"; the ", und" joins an unrelated second subject.

**F4** · Where: ch19_01.tex:16–17 · Severity: suggestion · Pattern: A
Now:
```tex
Potentialmulde mit der Tiefe \SI{\val{s191-De-eV}}{\electronvolt}, und doch bricht die Bindung schon
mit weniger Energie, weil
```
Proposed:
```tex
Potentialmulde mit der Tiefe \SI{\val{s191-De-eV}}{\electronvolt}. Doch die Bindung bricht schon
mit weniger Energie, weil
```
Reason: a participle opening, a value and a weil-clause in one sentence; the contrast reads better as its own sentence.

**F5** · Where: ch19_01.tex:26–27 · Severity: suggestion · Pattern: E
Now:
```tex
für die Elektronen allein lösen, mit festgehaltenen Kernen im
Abstand $R$.
```
Proposed:
```tex
für die Elektronen allein lösen und dabei die Kerne im
Abstand $R$ festhalten.
```
Reason: the "mit"-phrase hangs after the verb like an English trailing "with".

**F6** · Where: ch19_01.tex:34–35 · Severity: should-fix · Pattern: C
Now:
```tex
wobei $E_\mathrm{el}(R)$ die Energie der Elektronen bei Kernen ist, die im Abstand $R$ festgehalten
werden, und der zweite Term die Coulomb-Abstoßung der beiden Protonen.
```
Proposed:
```tex
wobei $E_\mathrm{el}(R)$ die Energie der Elektronen bei festem Kernabstand $R$ ist
und der zweite Term die Coulomb-Abstoßung der beiden Protonen.
```
Reason: after the relative clause the second subject "der zweite Term" has lost the "ist" it shares.

**F7** · Where: ch19_01.tex:36–37 · Severity: suggestion · Pattern: A
Now:
```tex
bewegen sich dann die Kerne wie eine Kugel, die auf einer Bahn rollt, und die Auftragung von $V$
gegen $R$ ist die \term{Potentialkurve} des Moleküls.
```
Proposed:
```tex
bewegen sich dann die Kerne wie eine Kugel, die auf einer Bahn rollt. Die Auftragung von $V$
gegen $R$ ist die \term{Potentialkurve} des Moleküls.
```
Reason: the definition of the potential-energy curve is a new statement, not a continuation of the image.

**F8** · Where: ch19_01.tex:43–44 · Severity: suggestion · Pattern: A
Now:
```tex
Ein Molekül aus mehr als zwei Atomen braucht mehrere
Abstände, um seine Gestalt festzulegen, und seine Energie wird zur Potentialfläche aus
```
Proposed:
```tex
Bei einem Molekül aus mehr als zwei Atomen braucht man
mehrere Abstände, um die Gestalt festzulegen; seine Energie wird zur Potentialfläche aus
```
Reason: "um seine Gestalt festzulegen" makes the molecule the agent; ", und seine Energie" starts a new subject.

**F9** · Where: ch19_01.tex:59–60 · Severity: suggestion · Pattern: B
Now:
```tex
\term{Gleichgewichtsbindungslänge} (der Gleichgewichtsabstand), der Wert, den Tabellen als
Bindungslänge angeben.
```
Proposed:
```tex
\term{Gleichgewichtsbindungslänge} (der Gleichgewichtsabstand); diesen Wert geben Tabellen als
Bindungslänge an.
```
Reason: a second trailing apposition after the bracketed alternative.

**F10** · Where: ch19_01.tex:66–69 · Severity: should-fix · Pattern: F
Now:
```tex
Thermische Stöße trennen ein Molekülpaar leicht, während
die Potentialmulde von $\mathrm{H_2}$ dagegen \val{s191-De-kT}-mal so tief ist wie $N_\mathrm{A}k_\mathrm{B}T$
bei Raumtemperatur (\SI{\val{s191-Troom}}{\kelvin}), wie Abbildung~\ref{fig-ch00-uni-energies} für
seine Bindungsenthalpie gezeigt hat.
```
Proposed:
```tex
Thermische Stöße trennen ein Molekülpaar leicht.
Die Potentialmulde von $\mathrm{H_2}$ ist dagegen \val{s191-De-kT}-mal so tief wie $N_\mathrm{A}k_\mathrm{B}T$
bei Raumtemperatur (\SI{\val{s191-Troom}}{\kelvin}); Abbildung~\ref{fig-ch00-uni-energies} hat das für
die Bindungsenthalpie von $\mathrm{H_2}$ gezeigt.
```
Reason: "während … dagegen" marks the contrast twice, and "seine" can point to the pair or to H2.

**F11** · Where: ch19_01.tex:85–86 · Severity: suggestion · Pattern: C
Now:
```tex
Nahe ihrem Minimum liegt die Kurve dicht an der Parabel, die Abschnitt~\ref{sec-ch15-oscillator}
durch Entwickeln der potentiellen Energie um den Boden der Potentialmulde gefunden hat,
```
Proposed:
```tex
Nahe ihrem Minimum liegt die Kurve dicht an der Parabel aus Abschnitt~\ref{sec-ch15-oscillator},
die sich durch Entwickeln der potentiellen Energie um den Boden der Potentialmulde ergibt,
```
Reason: in "die Abschnitt … gefunden hat" the relative pronoun can be read as subject.

**F12** · Where: ch19_01.tex:99–101 · Severity: suggestion · Pattern: A
Now:
```tex
$(V_2-V_1)/\Delta R$ und $(V_3-V_2)/\Delta R$, und die Änderung der Steigung pro
Schritt ist ein Schätzwert für die Krümmung am mittleren Punkt,
$\mathrm{d}^2V/\mathrm{d}R^2\approx(V_1-2V_2+V_3)/(\Delta R)^2$; damit sich $k_\mathrm{f}$ ergibt, muss
```
Proposed:
```tex
$(V_2-V_1)/\Delta R$ und $(V_3-V_2)/\Delta R$. Die Änderung der Steigung pro
Schritt ist ein Schätzwert für die Krümmung am mittleren Punkt,
$\mathrm{d}^2V/\mathrm{d}R^2\approx(V_1-2V_2+V_3)/(\Delta R)^2$. Damit sich $k_\mathrm{f}$ ergibt, muss
```
Reason: three steps of the Math note in one sentence of about 50 words.

**F13** · Where: ch19_01.tex:108–109 · Severity: suggestion · Pattern: E
Now:
```tex
Die Parabel mit dieser Krümmung folgt der Potentialmulde nahe
dem Boden in Abbildung~\ref{fig-ch19-pai-curve} eng.
```
Proposed:
```tex
In Abbildung~\ref{fig-ch19-pai-curve} folgt die Parabel mit dieser Krümmung der Potentialmulde
nahe dem Boden eng.
```
Reason: "dem Boden in Abbildung" ties the figure to the bottom of the well.

**F14** · Where: ch19_01.tex:118–121 · Severity: should-fix · Pattern: C
Now:
```tex
Dieser Wert stammt, wie die Werte für HF und $\mathrm{N_2}$
weiter unten, aus allen gemessenen Schwingungsniveaus, und er liegt etwas unter dem harmonischen
Schätzwert $\tfrac{1}{2}h\nu$ aus Abschnitt~\ref{sec-ch15-oscillator}, der
\SI{\val{s191-zpe-harm}}{\kilo\joule\per\mole} beträgt; der Grund ist, dass die wirkliche
```
Proposed:
```tex
Dieser Wert stammt, wie die Werte für HF und $\mathrm{N_2}$
weiter unten, aus allen gemessenen Schwingungsniveaus. Er liegt etwas unter dem harmonischen
Schätzwert von \SI{\val{s191-zpe-harm}}{\kilo\joule\per\mole}, den $\tfrac{1}{2}h\nu$ aus
Abschnitt~\ref{sec-ch15-oscillator} liefert; der Grund ist, dass die wirkliche
```
Reason: "der … beträgt" can point to "Abschnitt" as well as to "Schätzwert"; the ", und er" chain runs to 50 words.

**F15** · Where: ch19_01.tex:133 · Severity: should-fix · Pattern: C
Now:
```tex
Von beiden Größen ist die Dissoziationsenergie diejenige, die die Thermochemie misst.
```
Proposed:
```tex
Von beiden Größen misst die Thermochemie die Dissoziationsenergie.
```
Reason: in "die die Thermochemie misst" either noun can be the subject.

**F16** · Where: ch19_01.tex:138–141 · Severity: should-fix · Pattern: B
Now:
```tex
verwenden, sodass
$D_0=2\times\SI{\val{s191-dHf0-H}}{\kilo\joule\per\mole}$
${}=\SI{\val{s191-D0-kJ}}{\kilo\joule\per\mole}$ ist, oder \SI{\val{s191-D0-eV}}{\electronvolt} pro
Molekül.
```
Proposed:
```tex
verwenden. Damit ist
$D_0=2\times\SI{\val{s191-dHf0-H}}{\kilo\joule\per\mole}$
${}=\SI{\val{s191-D0-kJ}}{\kilo\joule\per\mole}$; pro Molekül sind das \SI{\val{s191-D0-eV}}{\electronvolt}.
```
Reason: the second value trails after the verb "ist".

**F17** · Where: ch19_01.tex:147–149 · Severity: should-fix · Pattern: B
Now:
```tex
Die Bindungsdissoziationsenthalpie von $\mathrm{H_2}$ aus Abschnitt~\ref{sec-ch03-formation},
\SI{\val{s191-b298-HH}}{\kilo\joule\per\mole}, ist um \SI{\val{s191-dH-th}}{\kilo\joule\per\mole}
größer als $D_0$, und doch beschreiben beide Zahlen dieselbe Bindung.
```
Proposed:
```tex
Die Bindungsdissoziationsenthalpie von $\mathrm{H_2}$ aus Abschnitt~\ref{sec-ch03-formation}
beträgt \SI{\val{s191-b298-HH}}{\kilo\joule\per\mole} und ist damit um \SI{\val{s191-dH-th}}{\kilo\joule\per\mole}
größer als $D_0$; doch beide Zahlen beschreiben dieselbe Bindung.
```
Reason: a value apposition between subject and verb (OS's R_H example, P3).

**F18** · Where: ch19_01.tex:152–155 · Severity: suggestion · Pattern: D
Now:
```tex
Der Unterschied hat die
Größe von $N_\mathrm{A}k_\mathrm{B}T$, das bei \SI{\val{s191-T298}}{\kelvin} den Wert
\SI{\val{s191-NAkT}}{\kilo\joule\per\mole} hat, und er spiegelt thermische Energie wider, keine andere
Bindung.
```
Proposed:
```tex
Der Unterschied liegt in der
Größenordnung von $N_\mathrm{A}k_\mathrm{B}T$ (bei \SI{\val{s191-T298}}{\kelvin} gleich
\SI{\val{s191-NAkT}}{\kilo\joule\per\mole}) und spiegelt thermische Energie wider, keine andere
Bindung.
```
Reason: "hat die Größe von" renders "is of the size of", and "hat … hat" repeats the verb.

**F19** · Where: ch19_01.tex:170–171 · Severity: suggestion · Pattern: G
Now:
```tex
Durch Division durch
\SI{\val{s191-eV-kJ}}{\kilo\joule\per\mole} in Elektronenvolt pro Molekül umrechnen.
```
Proposed:
```tex
Zum Umrechnen in Elektronenvolt pro Molekül
durch \SI{\val{s191-eV-kJ}}{\kilo\joule\per\mole} teilen.
```
Reason: "Durch Division durch" is nominal and repeats "durch".

**F20** · Where: ch19_01.tex:192–194 · Severity: suggestion · Pattern: B
Now:
```tex
Division durch
\SI{\val{s191-eV-kJ}}{\kilo\joule\per\mole} ergibt \SI{\val{s191-ex-De-eV}}{\electronvolt}, gegenüber
$D_0=\SI{\val{s191-ex-D0-eV}}{\electronvolt}$, und der Unterschied ist die Nullpunktsenergie.
```
Proposed:
```tex
Teilen wir durch
\SI{\val{s191-eV-kJ}}{\kilo\joule\per\mole}, so erhalten wir \SI{\val{s191-ex-De-eV}}{\electronvolt};
$D_0$ beträgt \SI{\val{s191-ex-D0-eV}}{\electronvolt}, und der Unterschied ist die Nullpunktsenergie.
```
Reason: the "gegenüber" tail puts a second value after the verb.

**F21** · Where: ch19_01.tex:204 · Severity: suggestion · Pattern: A
Now:
```tex
die leichtesten sind und am schnellsten schwingen, und eine höhere Schwingungsfrequenz bedeutet ein
```
Proposed:
```tex
die leichtesten sind und am schnellsten schwingen; eine höhere Schwingungsfrequenz bedeutet ein
```
Reason: after "weil … und …" a further ", und" reads as a third reason inside the weil-clause.

**F22** · Where: ch19_01.tex:211 · Severity: suggestion · Pattern: B
Now:
```tex
jedes Wasserstoffatom sein Elektron in seinem eigenen 1s-Orbital, Elektron 1 am Kern A in
```
Proposed:
```tex
jedes Wasserstoffatom sein Elektron in seinem eigenen 1s-Orbital: Elektron 1 am Kern A in
```
Reason: the comma makes the specification look like a further object.

**F23** · Where: ch19_01.tex:235–237 · Severity: suggestion · Pattern: B
Now:
```tex
Die Summe aus Gl.~\ref{eq-ch19-pai-vb}, die
ihr Vorzeichen behält, gehört daher zu gepaarten Spins, einem Singulett, und die Differenz zu
parallelen Spins, einem Triplett (Abschnitt~\ref{sec-ch18-terms}).
```
Proposed:
```tex
Die Summe aus Gl.~\ref{eq-ch19-pai-vb} behält
ihr Vorzeichen und gehört daher zu gepaarten Spins (einem Singulett), die Differenz zu
parallelen Spins (einem Triplett, Abschnitt~\ref{sec-ch18-terms}).
```
Reason: "die" after "Gl." can point to the equation; the appositions "einem Singulett" read as list items.

**F24** · Where: ch19_01.tex:237–239 · Severity: should-fix · Pattern: B
Now:
```tex
Eine Bindung auf diese Weise zu
beschreiben, als zwei Elektronen mit gepaarten Spins in Orbitalen der beiden Atome, ist die
\term{Valenzbindungstheorie} (VB-Theorie).
```
Proposed:
```tex
Die \term{Valenzbindungstheorie}
(VB-Theorie) beschreibt eine Bindung auf diese Weise: als zwei Elektronen mit gepaarten Spins in
Orbitalen der beiden Atome.
```
Reason: an apposition wedged between the infinitive subject and "ist"; German names the theory first.

**F25** · Where: ch19_01.tex:249–251 · Severity: suggestion · Pattern: B
Now:
```tex
Die gestrichelte Kurve ist aus der Summe in Gl.~\ref{eq-ch19-pai-vb} berechnet, mit
  gepaarten Spins, die strichpunktierte aus der Differenz, mit parallelen Spins, beide aus 1s-Orbitalen
  des Wasserstoffs aufgebaut.}
```
Proposed:
```tex
Die gestrichelte Kurve ist aus der Summe in Gl.~\ref{eq-ch19-pai-vb} mit
  gepaarten Spins berechnet, die strichpunktierte aus der Differenz mit parallelen Spins; beide Funktionen
  sind aus 1s-Orbitalen des Wasserstoffs aufgebaut.}
```
Reason: four comma-separated tails after "berechnet".

**F26** · Where: ch19_01.tex:258–259 · Severity: should-fix · Pattern: C
Now:
```tex
Die Integrale über die beiden
1s-Orbitale, die diese Terme erfordern, lassen sich geschlossen angeben, und unser Skript wertet sie
```
Proposed:
```tex
Für diese Terme braucht man Integrale über die beiden
1s-Orbitale. Diese Integrale lassen sich geschlossen angeben, und unser Skript wertet sie
```
Reason: in "die diese Terme erfordern" either noun can be the subject, and "die" can also point to the orbitals.

**F27** · Where: ch19_01.tex:270–272 · Severity: should-fix · Pattern: D
Now:
```tex
weil zwei Elektronen in
verschiedenen Orbitalen eines Kerns gewinnen, wenn sie einander ausweichen; zwischen zwei Kernen
gewinnt man mehr, wenn
```
Proposed:
```tex
weil zwei Elektronen in
verschiedenen Orbitalen eines Kerns Energie gewinnen, wenn sie einander ausweichen; zwischen zwei Kernen
ist der Gewinn größer, wenn
```
Reason: "gewinnen" without an object renders "gain" and reads as "win".

**F28** · Where: ch19_01.tex:276–278 · Severity: suggestion · Pattern: B
Now:
```tex
ergibt eine Potentialmulde von nur
\SI{\val{s191-simple-De}}{\electronvolt} Tiefe, \val{s191-simple-pct}\,\% der Tiefe mit beiden
Termen.
```
Proposed:
```tex
ergibt eine Potentialmulde von nur
\SI{\val{s191-simple-De}}{\electronvolt} Tiefe; das sind \val{s191-simple-pct}\,\% der Tiefe mit beiden
Termen.
```
Reason: trailing value apposition after "Tiefe".

**F29** · Where: ch19_01.tex:280 · Severity: suggestion · Pattern: A
Now:
```tex
beiden Atomen angehören lässt, und er hat in der klassischen Physik kein Gegenstück.
```
Proposed:
```tex
beiden Atomen angehören lässt; dieser Teil der Bindung hat in der klassischen Physik kein Gegenstück.
```
Reason: "er" can point to "Rest" or to "Term"; the English subject is the rest of the bond (see "for OS").

**F30** · Where: ch19_01.tex:282–284 · Severity: should-fix · Pattern: E
Now:
```tex
Ein Atom, dessen Elektronen schon
alle gepaart sind, wie Helium, hat keines anzubieten, und in diesem Bild bilden zwei Heliumatome
keine Bindung.
```
Proposed:
```tex
Ein Atom wie Helium, dessen Elektronen schon
alle gepaart sind, hat kein ungepaartes Elektron anzubieten; in diesem Bild bilden zwei Heliumatome
keine Bindung.
```
Reason: "keines" grammatically points to the neuter "Paar" of the previous sentence; "wie Helium" splits subject and verb (see "for OS").

**F31** · Where: ch19_01.tex:295–298 · Severity: should-fix · Pattern: B
Now:
```tex
Unser
Skript fügt sie zu Gl.~\ref{eq-ch19-pai-vb} hinzu, mit dem Koeffizienten, der die tiefste Energie
ergibt, dem \val{s191-ion-w}-Fachen des Koeffizienten des kovalenten Anteils, und die berechnete
Potentialmulde vertieft sich auf \SI{\val{s191-ion-De}}{\electronvolt}.
```
Proposed:
```tex
Unser
Skript fügt sie zu Gl.~\ref{eq-ch19-pai-vb} hinzu, und zwar mit dem Koeffizienten, der die tiefste Energie
ergibt; er beträgt das \val{s191-ion-w}-Fache des Koeffizienten des kovalenten Anteils. Die berechnete
Potentialmulde vertieft sich dadurch auf \SI{\val{s191-ion-De}}{\electronvolt}.
```
Reason: two trailing appositions after the verb particle, then a ", und" chain.

**F32** · Where: ch19_01.tex:309–311 · Severity: should-fix · Pattern: E
Now:
```tex
Das tun in
$\mathrm{H_2}$ zwei s-Orbitale, und ebenso ein p-Orbital, das entlang der Achse zeigt, mit einem
s-Orbital oder mit einem zweiten solchen p-Orbital.
```
Proposed:
```tex
In
$\mathrm{H_2}$ sind es zwei s-Orbitale; ebenso überlappt ein p-Orbital, das entlang der Achse zeigt, frontal mit einem
s-Orbital oder mit einem zweiten solchen p-Orbital.
```
Reason: the ellipsis "und ebenso ein p-Orbital … mit einem s-Orbital" leaves the reader to rebuild the verb.

**F33** · Where: ch19_01.tex:313 · Severity: suggestion · Pattern: B
Now:
```tex
Zwei p-Orbitale, die nebeneinander stehen, beide senkrecht zur Achse, überlappen sich dagegen ober-
```
Proposed:
```tex
Zwei p-Orbitale, die nebeneinander und beide senkrecht zur Achse stehen, überlappen sich dagegen ober-
```
Reason: the apposition "beide senkrecht zur Achse" sits between relative clause and verb.

**F34** · Where: ch19_01.tex:340–341 · Severity: should-fix · Pattern: B
Now:
```tex
so erhält man vier
ungepaarte Elektronen, zu Energiekosten, die zwei zusätzliche Bindungen wieder einbringen können.
```
Proposed:
```tex
so erhält man vier
ungepaarte Elektronen. Das kostet Energie, doch zwei zusätzliche Bindungen bringen sie wieder ein.
```
Reason: "zu Energiekosten, die …" is the English "at an energy cost that …" tail.

**F35** · Where: ch19_01.tex:371–372 · Severity: suggestion · Pattern: A
Now:
```tex
Mit zwei p-Orbitalen ergibt es drei sp$^2$-Hybridorbitale in einer Ebene, im
Winkel von \SI{\val{s191-tri0}}{\degree} zueinander, und das dritte p-Orbital, das senkrecht zu
```
Proposed:
```tex
Mit zwei p-Orbitalen ergibt es drei sp$^2$-Hybridorbitale in einer Ebene, im
Winkel von \SI{\val{s191-tri0}}{\degree} zueinander. Das dritte p-Orbital, das senkrecht zu
```
Reason: the π-bond orbital is a new subject after a list of properties.

**F36** · Where: ch19_01.tex:429–431 · Severity: suggestion · Pattern: C
Now:
```tex
Hybridorbitale
sind keine Kraft, die die Winkel festlegt, sondern eine Wahl von Orbitalen, die die Bindungen einer
schon bekannten Geometrie beschreibt.
```
Proposed:
```tex
Hybridorbitale
legen die Winkel nicht wie eine Kraft fest; sie sind eine Wahl von Orbitalen, mit der sich die Bindungen einer
schon bekannten Geometrie beschreiben lassen.
```
Reason: two "die die" relatives in one sentence; the second "die" can point to "Orbitalen".

**F37** · Where: ch19_01.tex:432–433 · Severity: suggestion · Pattern: B
Now:
```tex
Hybridorbitale mit
Zwischencharakter brauchen, so gemischt, dass sie zu dem Winkel passen, den das Molekül eben hat.
```
Proposed:
```tex
Hybridorbitale mit
Zwischencharakter brauchen; diese sind so gemischt, dass sie zu dem Winkel passen, den das Molekül eben hat.
```
Reason: the participle tail "so gemischt, dass …" trails after the verb.

### ch19_02.tex

**F38** · Where: ch19_02.tex:13–16 · Severity: should-fix · Pattern: A
Now:
```tex
Ein einziges gemeinsames Elektron ergibt also mehr als eine halbe Bindung, und
ein Elektronenpaar ist dafür nicht nötig, auch wenn die Bindung lockerer ist: etwa
\SI{\val{s192-re-spec}}{\pico\metre} lang gegenüber \SI{\val{s192-r-H2-pm}}{\pico\metre} in
$\mathrm{H_2}$, beides aus der Spektroskopie.
```
Proposed:
```tex
Ein einziges gemeinsames Elektron ergibt also mehr als eine halbe Bindung;
ein Elektronenpaar ist dafür nicht nötig. Die Bindung ist allerdings lockerer: Sie ist etwa
\SI{\val{s192-re-spec}}{\pico\metre} lang, die von $\mathrm{H_2}$ \SI{\val{s192-r-H2-pm}}{\pico\metre};
beide Werte stammen aus der Spektroskopie.
```
Reason: four statements in one sentence, ending in a value comparison after a colon.

**F39** · Where: ch19_02.tex:20–22 · Severity: should-fix · Pattern: E
Now:
```tex
Wir bauen nun das einfachste Molekülorbital für dieses Elektron, eine Summe der 1s-Orbitale beider
Atome, und lassen das Variationsprinzip aus Abschnitt~\ref{sec-ch18-approx} entscheiden, wie viel es
von jedem enthält.
```
Proposed:
```tex
Wir bauen nun für dieses Elektron das einfachste Molekülorbital, eine Summe der 1s-Orbitale beider
Atome. Wie viel das Orbital von jedem enthält, entscheidet das Variationsprinzip aus
Abschnitt~\ref{sec-ch18-approx}.
```
Reason: "es" can refer to the orbital or to the variation principle (both neuter).

**F40** · Where: ch19_02.tex:30–32 · Severity: suggestion · Pattern: B
Now:
```tex
so sitzt das Elektron im 1s-Orbital eines von
ihnen, $\varphi_\mathrm{A}$ am Kern A oder $\varphi_\mathrm{B}$ am Kern B, mit der Energie
$E_\mathrm{1s}=-E_\mathrm{h}/2$ eines Wasserstoffatoms;
```
Proposed:
```tex
so sitzt das Elektron im 1s-Orbital eines von
ihnen ($\varphi_\mathrm{A}$ am Kern A oder $\varphi_\mathrm{B}$ am Kern B) und hat die Energie
$E_\mathrm{1s}=-E_\mathrm{h}/2$ eines Wasserstoffatoms;
```
Reason: apposition plus a trailing "mit"-phrase after the verb.

**F41** · Where: ch19_02.tex:52–53 · Severity: suggestion · Pattern: D
Now:
```tex
ist eine Vermutung, und das Variationsprinzip macht
daraus eine Prüfung.
```
Proposed:
```tex
ist eine Vermutung; das Variationsprinzip macht
sie überprüfbar.
```
Reason: "macht daraus eine Prüfung" renders "turns it into a test".

**F42** · Where: ch19_02.tex:55–59 · Severity: should-fix · Pattern: A
Now:
```tex
dass das Elektron zu gleichen
Teilen geteilt wird, mit $c_\mathrm{A}=c_\mathrm{B}$. Setzt man die Steigungen der Energie gleich
null, so bestätigt sich dies als die tiefste Energie, es ergibt sich aber auch eine zweite Lösung,
$c_\mathrm{A}=-c_\mathrm{B}$, die höchste Energie, die die beiden Orbitale zulassen, und diese zweite
Kombination steigt stärker, als die erste fällt.
```
Proposed:
```tex
dass das Elektron beiden
Kernen zu gleichen Teilen angehört ($c_\mathrm{A}=c_\mathrm{B}$). Setzt man die Steigungen der Energie gleich
null, so bestätigt sich, dass diese Wahl die tiefste Energie ergibt. Es gibt aber auch eine zweite Lösung,
$c_\mathrm{A}=-c_\mathrm{B}$, mit der höchsten Energie, die mit den beiden Orbitalen möglich ist. Diese zweite
Kombination steigt stärker, als die erste fällt.
```
Reason: "zu gleichen Teilen geteilt" repeats the stem; "dies" (a choice of coefficients) is called an energy; the second sentence strings three statements over 40 words.

**F43** · Where: ch19_02.tex:63–65 · Severity: should-fix · Pattern: D
Now:
```tex
Die Energie der Testfunktion hängt vom Hamilton-Operator ab, und unserer ist der elektronische
Hamilton-Operator von $\mathrm{H_2^+}$, die kinetische Energie des Elektrons und seine Anziehung durch
beide Kerne,
```
Proposed:
```tex
Die Energie der Testfunktion hängt vom Hamilton-Operator ab. Hier ist das der elektronische
Hamilton-Operator von $\mathrm{H_2^+}$; er enthält die kinetische Energie des Elektrons und seine Anziehung durch
beide Kerne,
```
Reason: "und unserer ist" renders "and ours is"; the apposition after it lists the content.

**F44** · Where: ch19_02.tex:75–76 · Severity: should-fix · Pattern: E
Now:
```tex
Mit diesem Hamilton-Operator entscheiden drei Integrale über alle Orte des
Elektrons alles Weitere.
```
Proposed:
```tex
Mit diesem Hamilton-Operator bestimmen drei Integrale alles Weitere; jedes erstreckt sich
über alle Orte des Elektrons.
```
Reason: "entscheiden … über alle Orte" first reads as "decide about all positions".

**F45** · Where: ch19_02.tex:108 · Severity: suggestion · Pattern: A
Now:
```tex
verteilte Elektron durch das zweite Proton erfährt, und dasselbe gilt für $\varphi_\mathrm{B}$ mit
```
Proposed:
```tex
verteilte Elektron durch das zweite Proton erfährt. Dasselbe gilt für $\varphi_\mathrm{B}$ mit
```
Reason: the symmetry remark is a new statement after a participle-laden definition.

**F46** · Where: ch19_02.tex:120–121 · Severity: should-fix · Pattern: A
Now:
```tex
stoßen sich also ab, unmerklich, wenn sie weit voneinander entfernt sind, und stark, wenn sie sich
nahe sind, und die Bindung kann nicht von $\alpha$ allein herrühren.
```
Proposed:
```tex
stoßen sich also ab, unmerklich, wenn sie weit voneinander entfernt sind, und stark, wenn sie sich
nahe sind. Die Bindung kann daher nicht von $\alpha$ allein herrühren.
```
Reason: the conclusion arrives as a third "und" member after two "und … wenn" pairs.

**F47** · Where: ch19_02.tex:123–124 · Severity: suggestion · Pattern: B
Now:
```tex
Sie rührt vom dritten Integral her, dem \term{Resonanzintegral}, einem gemischten Term zwischen den
beiden Orbitalen.
```
Proposed:
```tex
Sie rührt vom dritten Integral her, dem \term{Resonanzintegral}; es ist ein gemischter Term zwischen den
beiden Orbitalen.
```
Reason: double dative apposition after the verb particle.

**F48** · Where: ch19_02.tex:176–178 · Severity: should-fix · Pattern: B
Now:
```tex
Wir leiten beide Seiten nach $c_\mathrm{A}$ ab, bei festem $c_\mathrm{B}$
(Abschnitt~\ref{sec-ch02-dependence}), links mit der Produktregel, und setzen die partielle Ableitung
von $E$ gleich null, eine Bedingung, die im Minimum der Energie gilt und ebenso in ihrem Maximum.
```
Proposed:
```tex
Wir leiten beide Seiten bei festem $c_\mathrm{B}$ nach $c_\mathrm{A}$ ab
(Abschnitt~\ref{sec-ch02-dependence}), links mit der Produktregel, und setzen die partielle Ableitung
von $E$ gleich null. Diese Bedingung gilt im Minimum der Energie und ebenso in ihrem Maximum.
```
Reason: "bei festem c_B" trails after the verb particle, and the sentence ends in an apposition with a relative clause.

**F49** · Where: ch19_02.tex:181–183 · Severity: suggestion · Pattern: G
Now:
```tex
Teilen durch 2 und Bringen aller Terme auf eine Seite ergibt
$(\alpha-E)c_\mathrm{A}+(\beta-ES)c_\mathrm{B}=0$, die erste der Gleichungen~\ref{eq-ch19-lca-secular},
in der jetzt $-ES$ neben $\beta$ steht.
```
Proposed:
```tex
Teilen wir durch 2 und bringen alle Terme auf eine Seite, so erhalten wir
$(\alpha-E)c_\mathrm{A}+(\beta-ES)c_\mathrm{B}=0$, die erste der Gleichungen~\ref{eq-ch19-lca-secular};
in ihr steht jetzt $-ES$ neben $\beta$.
```
Reason: "Teilen … und Bringen aller Terme" is nominal; "in der" can point to the equation or to its first member.

**F50** · Where: ch19_02.tex:191–192 · Severity: suggestion · Pattern: A
Now:
```tex
sodass beide dasselbe aussagen, und das ist genau dann der Fall, wenn $ad-bc$, die
$2\times2$-Determinante der Koeffizienten (Abschnitt~\ref{sec-ch18-pauli}), null ist.
```
Proposed:
```tex
sodass beide dasselbe aussagen. Das ist genau dann der Fall, wenn die
$2\times2$-Determinante $ad-bc$ der Koeffizienten (Abschnitt~\ref{sec-ch18-pauli}) null ist.
```
Reason: ", und das ist …" adds a new statement, and the apposition separates subject and "null ist".

**F51** · Where: ch19_02.tex:216 · Severity: should-fix · Pattern: E
Now:
```tex
$E_+$ wird sich als die tiefere erweisen, die in Abschnitt~\ref{sec-ch18-approx} den Namen $E_-$ trägt.
```
Proposed:
```tex
$E_+$ wird sich als die tiefere erweisen; in Abschnitt~\ref{sec-ch18-approx} heißt die tiefere Lösung $E_-$.
```
Reason: the relative clause seems to give E₊ a second name within the same sentence.

**F52** · Where: ch19_02.tex:230–231 · Severity: should-fix · Pattern: A
Now:
```tex
wenn $\beta-\alpha S$ negativ ist, und die geschlossenen Ausdrücke der
Integrale ergeben bei jedem Abstand ein negatives $\beta-\alpha S$;
```
Proposed:
```tex
wenn $\beta-\alpha S$ negativ ist. Die geschlossenen Ausdrücke der
Integrale ergeben bei jedem Abstand ein negatives $\beta-\alpha S$;
```
Reason: the ", und" after the wenn-clause reads first as part of the dass-clause.

**F53** · Where: ch19_02.tex:239–240 · Severity: suggestion · Pattern: E
Now:
```tex
verstärkt die Summe die Amplitude dort, wo beide Teile groß sind, zwischen den Kernen, während die
Differenz sie dort auslöscht.
```
Proposed:
```tex
verstärkt die Summe die Amplitude zwischen den Kernen, wo beide Teile groß sind, während die
Differenz sie dort auslöscht.
```
Reason: the place "zwischen den Kernen" trails after the clause that describes it.

**F54** · Where: ch19_02.tex:241–243 · Severity: should-fix · Pattern: F
Now:
```tex
doch das relative
Vorzeichen der beiden Teile entscheidet darüber, wo das Elektron anzutreffen ist, und über $\beta$
auch darüber, welche Energie es hat.
```
Proposed:
```tex
doch das relative
Vorzeichen der beiden Teile entscheidet, wo das Elektron anzutreffen ist, und legt über $\beta$
auch seine Energie fest.
```
Reason: "über β auch darüber" uses "über" in two senses side by side.

**F55** · Where: ch19_02.tex:247–248 · Severity: should-fix · Pattern: B
Now:
```tex
Die beiden Energien aus Gl.~\ref{eq-ch19-lca-epm} vergleicht man am besten von $\alpha$ aus, der
Energie, die das Elektron ohne Mischung in jedem der beiden Atomorbitale hätte.
```
Proposed:
```tex
Am besten vergleicht man die beiden Energien aus Gl.~\ref{eq-ch19-lca-epm} mit $\alpha$, der
Energie, die das Elektron ohne Mischung in jedem der beiden Atomorbitale hätte.
```
Reason: the apposition follows the particle "aus", not its noun α.

**F56** · Where: ch19_02.tex:264–266 · Severity: should-fix · Pattern: C
Now:
```tex
weil ein
Elektron am Atom A dann dieselbe Energie hat wie eines am Atom B, und erst die Kopplung
$\beta-\alpha S$, die die Überlappung der beiden Orbitale braucht, spaltet sie in zwei Niveaus auf.
```
Proposed:
```tex
weil ein
Elektron am Atom A dann dieselbe Energie hat wie eines am Atom B. Erst die Kopplung
$\beta-\alpha S$ spaltet sie in zwei Niveaus auf, und diese Kopplung setzt voraus, dass sich die beiden Orbitale überlappen.
```
Reason: in "die die Überlappung … braucht" either noun can be the subject.

**F57** · Where: ch19_02.tex:273–274 · Severity: should-fix · Pattern: C
Now:
```tex
Dieselbe Überlappung, die die Bindung möglich macht, macht also das antibindende Orbital zum
teureren der beiden.
```
Proposed:
```tex
Die Überlappung ermöglicht also die Bindung und macht zugleich das antibindende Orbital zum
teureren der beiden.
```
Reason: "die die Bindung möglich macht" can be read with "Bindung" as subject; "macht … macht".

**F58** · Where: ch19_02.tex:278–282 · Severity: should-fix · Pattern: C
Now:
```tex
  V_\pm(R)=E_\pm+\frac{e^2}{4\pi\varepsilon_0R},
  \label{eq-ch19-lca-curve}
\end{equation}
die Abbildung~\ref{fig-ch19-lca-curves} bezogen auf ein Wasserstoffatom und ein weit entferntes Proton
zeigt, deren Energie $E_\mathrm{1s}$ ist.
```
Proposed:
```tex
  V_\pm(R)=E_\pm+\frac{e^2}{4\pi\varepsilon_0R}.
  \label{eq-ch19-lca-curve}
\end{equation}
Abbildung~\ref{fig-ch19-lca-curves} zeigt sie, bezogen auf ein Wasserstoffatom und ein weit entferntes
Proton mit der gemeinsamen Energie $E_\mathrm{1s}$.
```
Reason: "die Abbildung … zeigt" can be read with "die" as subject, and "deren" can point to the proton alone.

**F59** · Where: ch19_02.tex:308–310 · Severity: suggestion · Pattern: E
Now:
```tex
Gesucht sind die Energien des bindenden und des antibindenden Orbitals von $\mathrm{H_2^+}$ und die
beiden Kurven aus Gl.~\ref{eq-ch19-lca-curve}, bezogen auf ein Wasserstoffatom und ein weit
entferntes Proton, bei $R=\val{s192-ex-R}\,a_0$ (\SI{\val{s192-ex-Rpm}}{\pico\metre}).
```
Proposed:
```tex
Gesucht sind bei $R=\val{s192-ex-R}\,a_0$ (\SI{\val{s192-ex-Rpm}}{\pico\metre}) die Energien des
bindenden und des antibindenden Orbitals von $\mathrm{H_2^+}$ und die beiden Kurven aus
Gl.~\ref{eq-ch19-lca-curve}, bezogen auf ein Wasserstoffatom und ein weit entferntes Proton.
```
Reason: the distance, the condition of the whole task, comes last after an apposition.

**F60** · Where: ch19_02.tex:380–381 · Severity: should-fix · Pattern: B
Now:
```tex
ist von der exakten Energie eines Wasserstoffatoms und eines weit
entfernten Protons aus gemessen, $-E_\mathrm{h}/2$;
```
Proposed:
```tex
ist von der exakten Energie $-E_\mathrm{h}/2$ eines Wasserstoffatoms und eines weit
entfernten Protons aus gemessen;
```
Reason: the formula naming the energy stands after the verb (§3c).

**F61** · Where: ch19_02.tex:408–409 · Severity: should-fix · Pattern: B
Now:
```tex
mit $D_\mathrm{e}$ von der Energie eines Wasserstoffatoms mit unendlich schwerem
  Kern aus gemessen, $-E_\mathrm{h}/2$.
```
Proposed:
```tex
mit $D_\mathrm{e}$ von der Energie $-E_\mathrm{h}/2$ eines Wasserstoffatoms mit unendlich schwerem
  Kern aus gemessen.
```
Reason: as F60, in the table note.

**F62** · Where: ch19_02.tex:415–416 · Severity: suggestion · Pattern: D
Now:
```tex
als effektive Kernladung $Z_\mathrm{eff}$ im Sinne von
Abschnitt~\ref{sec-ch18-helium}
```
Proposed:
```tex
als effektive Kernladung $Z_\mathrm{eff}$ wie in
Abschnitt~\ref{sec-ch18-helium}
```
Reason: "im Sinne von" is one of OS's calques (P3).

**F63** · Where: ch19_02.tex:423–424 · Severity: suggestion · Pattern: A
Now:
```tex
für ein Elektron, das zwei Protonen zugleich
spürt, und das ist vermutlich der Hauptgrund,
```
Proposed:
```tex
für ein Elektron, das zwei Protonen zugleich
spürt. Das ist vermutlich der Hauptgrund,
```
Reason: "und das" after a relative clause can be read as a second relative clause.

**F64** · Where: ch19_02.tex:438–440 · Severity: should-fix · Pattern: B
Now:
```tex
eine Gesamtenergie von $\val{s192-lcao-Emin}\,E_\mathrm{h}$, gegenüber
$\val{s192-db-aqz-E4}\,E_\mathrm{h}$ mit dem größten Basissatz, ein Fehler von nur
\val{s192-Etot-pct}\,\%.
```
Proposed:
```tex
eine Gesamtenergie von $\val{s192-lcao-Emin}\,E_\mathrm{h}$, der größte
Basissatz $\val{s192-db-aqz-E4}\,E_\mathrm{h}$; der Fehler beträgt nur
\val{s192-Etot-pct}\,\%.
```
Reason: a "gegenüber" tail and a trailing apposition after the object.

**F65** · Where: ch19_02.tex:446–448 · Severity: suggestion · Pattern: G
Now:
```tex
Ionisieren von $\mathrm{H_2}$ und anschließendes Dissoziieren von
$\mathrm{H_2^+}$ führt zu H und $\mathrm{H^+}$, und ebenso Dissoziieren von $\mathrm{H_2}$ und
anschließendes Ionisieren eines Atoms.
```
Proposed:
```tex
Ionisiert man $\mathrm{H_2}$ und dissoziiert dann
$\mathrm{H_2^+}$, so erhält man H und $\mathrm{H^+}$; dasselbe ergibt sich, wenn man $\mathrm{H_2}$
dissoziiert und dann ein Atom ionisiert.
```
Reason: four nominalized verbs; the second path is an elliptical tail without a verb.

**F66** · Where: ch19_02.tex:461–463 · Severity: should-fix · Pattern: C
Now:
```tex
Die Nullpunktsenergie der Schwingung des Ions, die nach seinen gemessenen
Schwingungskonstanten \SI{\val{s192-zpe-ev}}{\electronvolt} beträgt, ergibt zu $D_0$ addiert die Tiefe der
Potentialmulde,
```
Proposed:
```tex
Die Nullpunktsenergie der Schwingung des Ions beträgt nach seinen gemessenen
Schwingungskonstanten \SI{\val{s192-zpe-ev}}{\electronvolt}. Zu $D_0$ addiert, ergibt sie die Tiefe der
Potentialmulde,
```
Reason: a relative clause with a value and a participle phrase both sit between subject and object.

**F67** · Where: ch19_02.tex:464–466 · Severity: suggestion · Pattern: B
Now:
```tex
Die größte Rechnung bleibt nur
um \SI{\val{s192-gap-meV}}{\milli\electronvolt} dahinter zurück, in guter Übereinstimmung, und keine
Sprosse der Leiter liegt jenseits davon,
```
Proposed:
```tex
Die größte Rechnung stimmt damit gut
überein; sie bleibt nur um \SI{\val{s192-gap-meV}}{\milli\electronvolt} dahinter zurück. Keine
Sprosse der Leiter liegt jenseits davon,
```
Reason: "in guter Übereinstimmung" dangles after the verb particle.

**F68** · Where: ch19_02.tex:468–470 · Severity: should-fix · Pattern: B
Now:
```tex
Die spektroskopische
Bindungslänge, \SI{\val{s192-re-spec}}{\pico\metre}, die indirekt aus dem Spektrum von $\mathrm{H_2}$
stammt, liegt weniger als ein Pikometer vom berechneten Minimum entfernt.
```
Proposed:
```tex
Die spektroskopische
Bindungslänge von \SI{\val{s192-re-spec}}{\pico\metre} stammt indirekt aus dem Spektrum von $\mathrm{H_2}$
und liegt weniger als ein Pikometer vom berechneten Minimum entfernt.
```
Reason: value apposition and relative clause between subject and verb.

**F69** · Where: ch19_02.tex:479–482 · Severity: should-fix · Pattern: B
Now:
```tex
Im bindenden Orbital beträgt die Dichte in der Mitte
$\val{s192-f2-midp}\,a_0^{-3}$, \val{s192-f2-midpct}\,\% mehr als der atomare Mittelwert von
$\val{s192-f2-midavg}\,a_0^{-3}$. An jedem Kern ist sie kleiner, $\val{s192-f2-nucp}\,a_0^{-3}$
gegenüber $\val{s192-f2-nucavg}\,a_0^{-3}$.
```
Proposed:
```tex
Im bindenden Orbital beträgt die Dichte in der Mitte
$\val{s192-f2-midp}\,a_0^{-3}$; das sind \val{s192-f2-midpct}\,\% mehr als der atomare Mittelwert von
$\val{s192-f2-midavg}\,a_0^{-3}$. An jedem Kern ist sie mit $\val{s192-f2-nucp}\,a_0^{-3}$ kleiner
als der Mittelwert von $\val{s192-f2-nucavg}\,a_0^{-3}$.
```
Reason: two values directly after each other separated only by a comma; then a "gegenüber" tail after the verb.

**F70** · Where: ch19_02.tex:501–502 · Severity: suggestion · Pattern: G
Now:
```tex
Das antibindende Orbital tut das Gegenteil, weil die Subtraktion von $\varphi_\mathrm{B}$ von
$\varphi_\mathrm{A}$ die beiden überall dort exakt auslöscht, wo sie gleich sind.
```
Proposed:
```tex
Das antibindende Orbital tut das Gegenteil: Zieht man $\varphi_\mathrm{B}$ von
$\varphi_\mathrm{A}$ ab, so löschen sich die beiden überall dort exakt aus, wo sie gleich sind.
```
Reason: "die Subtraktion von … von …" is nominal and doubles "von".

**F71** · Where: ch19_02.tex:509–511 · Severity: suggestion · Pattern: A
Now:
```tex
Die bindende
Dichte bildet eine Wolke, die beide Kerne umschließt, mit einer flachen Taille in der Mitte, und die
antibindende Dichte bildet zwei getrennte Keulen, eine um jeden Kern, durch die Knotenebene geschieden.
```
Proposed:
```tex
Die bindende
Dichte bildet eine Wolke um beide Kerne mit einer flachen Taille in der Mitte. Die
antibindende Dichte bildet zwei getrennte Keulen, eine um jeden Kern; die Knotenebene trennt sie.
```
Reason: two shapes, three trailing phrases and an ", und" in one sentence.

**F72** · Where: ch19_02.tex:513–515 · Severity: should-fix · Pattern: C
Now:
```tex
Das Bild aus Abschnitt~\ref{sec-ch19-pairbond}, gemeinsame Elektronen zwischen zwei Kernen, die
sie beide anziehen, ist nützlich, auch wenn eine vollständige Erklärung auch die kinetische Energie
des Elektrons einbezieht und über diesen Abschnitt hinausgeht.
```
Proposed:
```tex
Nützlich ist das Bild aus Abschnitt~\ref{sec-ch19-pairbond}: Gemeinsame Elektronen sitzen
zwischen zwei Kernen und werden von beiden angezogen. Eine vollständige Erklärung bezieht allerdings
auch die kinetische Energie des Elektrons ein und geht über diesen Abschnitt hinaus.
```
Reason: in "Kernen, die sie beide anziehen" both pronouns are plural, so either can attract the other; "auch … auch".

**F73** · Where: ch19_02.tex:520–521 · Severity: suggestion · Pattern: A
Now:
```tex
Im bindenden Orbital senkt dieses einzelne Elektron die Energie so weit, dass es zwei Protonen
zusammenhält, und schon die einfachste Testfunktion liefert
```
Proposed:
```tex
Im bindenden Orbital senkt dieses einzelne Elektron die Energie so weit, dass es zwei Protonen
zusammenhält. Schon die einfachste Testfunktion liefert
```
Reason: ", und schon" after the dass-clause reads as part of it.

### ch19_03.tex

**F74** · Where: ch19_03.tex:6–7 · Severity: should-fix · Pattern: D
Now:
```tex
die Bindungsordnung, die sich daraus ergibt, folgt
Bindungslänge und Bindungsstärke,
```
Proposed:
```tex
die Bindungsordnung, die sich daraus ergibt, geht mit
Bindungslänge und Bindungsstärke einher,
```
Reason: "folgt Bindungslänge" renders "tracks" and reads as if the order followed from the length.

**F75** · Where: ch19_03.tex:9–12 · Severity: should-fix · Pattern: C
Now:
```tex
länger als die von $\mathrm{N_2}$, und die Energie, die nötig
ist, um das Molekül in Atome zu spalten, fällt von \SI{\val{s193-d0ev-n2}}{\electronvolt} auf
\SI{\val{s193-d0ev-n2p}}{\electronvolt}, wie man es erwartet, wenn weniger Elektronen übrig sind, die
die Kerne zusammenhalten.
```
Proposed:
```tex
länger als die von $\mathrm{N_2}$. Die Energie, die nötig
ist, um das Molekül in Atome zu spalten, fällt von \SI{\val{s193-d0ev-n2}}{\electronvolt} auf
\SI{\val{s193-d0ev-n2p}}{\electronvolt}. Das erwartet man, wenn weniger Elektronen übrig sind, um
die Kerne zusammenzuhalten.
```
Reason: in "Elektronen …, die die Kerne zusammenhalten" both nouns are plural, so either can hold the other; the sentence runs to 50 words.

**F76** · Where: ch19_03.tex:15–16 · Severity: suggestion · Pattern: B
Now:
```tex
Die Lewis-Formeln, eine Dreifachbindung für $\mathrm{N_2}$
und eine Doppelbindung für $\mathrm{O_2}$, liefern keinen Grund
```
Proposed:
```tex
Die Lewis-Formeln mit einer Dreifachbindung für $\mathrm{N_2}$
und einer Doppelbindung für $\mathrm{O_2}$ liefern keinen Grund
```
Reason: apposition between subject and verb.

**F77** · Where: ch19_03.tex:22–24 · Severity: should-fix · Pattern: E
Now:
```tex
Nach den Regeln besetzt, nach denen auch Atomorbitale besetzt werden,
gibt die Leiter $\mathrm{N_2}$ ein bindendes Orbital als höchstes besetztes Niveau und $\mathrm{O_2}$
ein antibindendes.
```
Proposed:
```tex
Besetzen wir die Leiter nach denselben Regeln wie Atomorbitale, so ist bei
$\mathrm{N_2}$ das höchste besetzte Niveau ein bindendes Orbital, bei $\mathrm{O_2}$
ein antibindendes.
```
Reason: participle opening with "besetzt … besetzt", then "gibt die Leiter N2 ein Orbital" with the dative before the subject's role is clear.

**F78** · Where: ch19_03.tex:33–34 · Severity: suggestion · Pattern: A
Now:
```tex
ein
2s- und drei 2p-Orbitale, und wir legen die Bindung entlang der $z$-Achse.
```
Proposed:
```tex
ein
2s- und drei 2p-Orbitale. Die Bindung legen wir entlang der $z$-Achse.
```
Reason: an unrelated convention joined to a list by ", und".

**F79** · Where: ch19_03.tex:57–58 · Severity: suggestion · Pattern: A
Now:
```tex
haben deshalb dieselbe Energie, und die beiden
antibindenden $\pi$-Orbitale sind ebenso gleich.
```
Proposed:
```tex
haben deshalb dieselbe Energie; dasselbe gilt
für die beiden antibindenden $\pi$-Orbitale.
```
Reason: "ebenso gleich" leaves open what they equal.

**F80** · Where: ch19_03.tex:62 · Severity: should-fix · Pattern: C
Now:
```tex
sind die Elektronenpaare, die sie besetzen.
```
Proposed:
```tex
sind Elektronenpaare in diesen Orbitalen.
```
Reason: in "die Elektronenpaare, die sie besetzen" both pronouns are plural, so either can occupy the other.

**F81** · Where: ch19_03.tex:104–105 · Severity: suggestion · Pattern: E
Now:
```tex
Diese Reihenfolge findet man für $\mathrm{O_2}$ und
$\mathrm{F_2}$, rechts in Abbildung~\ref{fig-ch19-dia-mo}.
```
Proposed:
```tex
Diese Reihenfolge findet man für $\mathrm{O_2}$ und
$\mathrm{F_2}$ (Abbildung~\ref{fig-ch19-dia-mo}, rechts).
```
Reason: trailing place apposition after the object.

**F82** · Where: ch19_03.tex:111–112 · Severity: suggestion · Pattern: E
Now:
```tex
die beiden antibindenden $1\pi_\mathrm{g}$-Orbitale einfach besetzen, mit parallelen
  Spins.
```
Proposed:
```tex
die beiden antibindenden $1\pi_\mathrm{g}$-Orbitale mit parallelen Spins
  einfach besetzen.
```
Reason: the manner phrase trails after the verb.

**F83** · Where: ch19_03.tex:137–139 · Severity: should-fix · Pattern: E
Now:
```tex
Sie legt den
Magnetismus von $\mathrm{B_2}$ fest, wie wir weiter unten zeigen, und das Elektron, das $\mathrm{N_2}$
als erstes abgibt.
```
Proposed:
```tex
Sie legt den
Magnetismus von $\mathrm{B_2}$ fest, wie wir weiter unten zeigen, und bestimmt, welches Elektron $\mathrm{N_2}$
als erstes abgibt.
```
Reason: the second object follows the verb particle and the wie-clause; in "das Elektron, das N2 … abgibt" both nouns are neuter, so either can be the subject.

**F84** · Where: ch19_03.tex:147–149 · Severity: should-fix · Pattern: B
Now:
```tex
also bringt $\mathrm{N_2}$
insgesamt \val{s193-ve-n2} Elektronen im Diagramm links in Abbildung~\ref{fig-ch19-dia-mo} unter. Seine
Konfiguration, wie bei Atomen geschrieben, mit jedem Molekülorbital in Klammern, lautet
```
Proposed:
```tex
also sind für $\mathrm{N_2}$
insgesamt \val{s193-ve-n2} Elektronen im Diagramm links in Abbildung~\ref{fig-ch19-dia-mo} unterzubringen. Wie
bei Atomen geschrieben, mit jedem Molekülorbital in Klammern, lautet die Konfiguration von $\mathrm{N_2}$
```
Reason: "N2 bringt Elektronen unter" makes the molecule the agent; two appositions separate "Konfiguration" from "lautet".

**F85** · Where: ch19_03.tex:172–173 · Severity: suggestion · Pattern: B
Now:
```tex
woraus sich $\tfrac{1}{2}(\val{s193-nb-o2}-\val{s193-na-o2})=\val{s193-bo-o2}$ ergibt, die
Doppelbindung.
```
Proposed:
```tex
woraus sich $\tfrac{1}{2}(\val{s193-nb-o2}-\val{s193-na-o2})=\val{s193-bo-o2}$ ergibt; das ist die
Doppelbindung.
```
Reason: trailing apposition after the verb.

**F86** · Where: ch19_03.tex:178–179 · Severity: suggestion · Pattern: B
Now:
```tex
Neon würde auch $3\sigma_\mathrm{u}$ auffüllen, mit gleich
vielen bindenden und antibindenden Elektronen und der Bindungsordnung \val{s193-bo-ne2}.
```
Proposed:
```tex
Neon würde auch $3\sigma_\mathrm{u}$ auffüllen; dann gäbe es gleich
viele bindende und antibindende Elektronen und die Bindungsordnung \val{s193-bo-ne2}.
```
Reason: the result trails as a "mit"-phrase after the verb.

**F87** · Where: ch19_03.tex:187–188 · Severity: should-fix · Pattern: C
Now:
```tex
$\mathrm{H_2}$, die erste Zeile von Tabelle~\ref{tab-ch19-dia-order}, ist das einzige Molekül, das
dieses Kapitel in beiden Bildern beschreibt, und die beiden lassen sich Term für Term vergleichen.
```
Proposed:
```tex
$\mathrm{H_2}$ (erste Zeile von Tabelle~\ref{tab-ch19-dia-order}) ist das einzige Molekül, das
in diesem Kapitel in beiden Bildern beschrieben wird; die beiden Bilder lassen sich Term für Term vergleichen.
```
Reason: in "das dieses Kapitel … beschreibt" either noun can be the subject; "die beiden" has no noun.

**F88** · Where: ch19_03.tex:245–246 · Severity: suggestion · Pattern: C
Now:
```tex
Die Dreifachbindung des Stickstoffs, die Abschnitt~\ref{sec-ch11-catalysis} eine der stärksten
Bindungen der Chemie genannt hat, ist
```
Proposed:
```tex
Die Dreifachbindung des Stickstoffs, in Abschnitt~\ref{sec-ch11-catalysis} eine der stärksten
Bindungen der Chemie genannt, ist
```
Reason: "die Abschnitt … genannt hat" can be read with "die" as subject.

**F89** · Where: ch19_03.tex:246–250 · Severity: should-fix · Pattern: E
Now:
```tex
Für $\mathrm{O_2}$
ist der Wert \SI{\val{s193-d0-o2}}{\kilo\joule\per\mole} das Gegenstück bei
\SI{\val{s193-zeroK}}{\kelvin} zur Dissoziationsenthalpie aus Abschnitt~\ref{sec-ch03-formation}. Diese
Enthalpie ist um \SI{\val{s193-oo-298diff}}{\kilo\joule\per\mole} größer, aus dem Grund, den
Abschnitt~\ref{sec-ch19-pairbond} genannt hat.
```
Proposed:
```tex
Für $\mathrm{O_2}$
ist der Wert \SI{\val{s193-d0-o2}}{\kilo\joule\per\mole} bei \SI{\val{s193-zeroK}}{\kelvin} das Gegenstück
zur Dissoziationsenthalpie aus Abschnitt~\ref{sec-ch03-formation}. Diese
Enthalpie ist aus dem in Abschnitt~\ref{sec-ch19-pairbond} genannten Grund um
\SI{\val{s193-oo-298diff}}{\kilo\joule\per\mole} größer.
```
Reason: "bei 0 K" splits "Gegenstück" from its complement; the reason trails after the verb, and "den Abschnitt … genannt hat" can be read with "den" as object or the section as object.

**F90** · Where: ch19_03.tex:256–257 · Severity: should-fix · Pattern: C
Now:
```tex
Sie drängen sich auf engem Raum zwischen zwei kleinen Atomen und stoßen einander ab,
eine Wirkung, die die Zählung bindender minus antibindender Elektronen übergeht.
```
Proposed:
```tex
Sie drängen sich auf engem Raum zwischen zwei kleinen Atomen und stoßen einander ab.
Die Zählung bindender minus antibindender Elektronen übergeht diese Wirkung.
```
Reason: in "eine Wirkung, die die Zählung … übergeht" either noun can be the subject.

**F91** · Where: ch19_03.tex:265–266 · Severity: suggestion · Pattern: D
Now:
```tex
treffen die letzten beiden Valenzelektronen von $\mathrm{O_2}$ auf das $1\pi_\mathrm{g}$-Paar, zwei
antibindende Orbitale gleicher Energie.
```
Proposed:
```tex
gelangen die letzten beiden Valenzelektronen von $\mathrm{O_2}$ in das $1\pi_\mathrm{g}$-Paar aus zwei
antibindenden Orbitalen gleicher Energie.
```
Reason: "treffen auf" renders "meet"; the apposition trails.

**F92** · Where: ch19_03.tex:278–280 · Severity: should-fix · Pattern: E
Now:
```tex
Der Unterschied zwischen den
beiden Flüssigkeiten ist also keiner der Bindungsordnung, denn beide Moleküle haben Mehrfachbindungen,
sondern einer des Spins.
```
Proposed:
```tex
Beide Moleküle haben
Mehrfachbindungen; der Unterschied zwischen den beiden Flüssigkeiten liegt also nicht in der Bindungsordnung,
sondern im Spin.
```
Reason: the denn-clause splits "keiner … sondern einer", and "einer des Spins" is a stiff nominal ellipsis.

**F93** · Where: ch19_03.tex:292 · Severity: suggestion · Pattern: B
Now:
```tex
das Orbitaldiagramm ergibt dieselbe Bindungsordnung, \val{s193-bo-o2}.
```
Proposed:
```tex
das Orbitaldiagramm ergibt dieselbe Bindungsordnung \val{s193-bo-o2}.
```
Reason: the value belongs directly to its noun.

**F94** · Where: ch19_03.tex:302–304 · Severity: should-fix · Pattern: C
Now:
```tex
Gemessen ist für $\mathrm{B_2}$ ein Triplett als Grundzustand, was nur die gemischte Reihenfolge
erklärt, und $\mathrm{B_2}$ ist neben $\mathrm{O_2}$ das zweite paramagnetische Molekül in
Tabelle~\ref{tab-ch19-dia-order}.
```
Proposed:
```tex
Gemessen ist für $\mathrm{B_2}$ ein Triplett als Grundzustand; erklären lässt sich das nur mit der gemischten
Reihenfolge. Neben $\mathrm{O_2}$ ist $\mathrm{B_2}$ das zweite paramagnetische Molekül in
Tabelle~\ref{tab-ch19-dia-order}.
```
Reason: "was nur die gemischte Reihenfolge erklärt" reads first as "which explains only the mixed order".

**F95** · Where: ch19_03.tex:317–318 · Severity: should-fix · Pattern: B
Now:
```tex
Das \opchemterm{höchste besetzte
Molekülorbital}\index{höchstes besetztes Molekülorbital (HOMO)}, kurz HOMO, von $\mathrm{N_2}$ ist
```
Proposed:
```tex
Das \opchemterm{höchste besetzte
Molekülorbital}\index{höchstes besetztes Molekülorbital (HOMO)} (kurz HOMO) von $\mathrm{N_2}$ ist
```
Reason: the comma apposition "kurz HOMO," cuts "von N2" off from its noun.

**F96** · Where: ch19_03.tex:323–325 · Severity: suggestion · Pattern: B
Now:
```tex
Beide Bindungen sind
\SI{\val{s193-re-n2p}}{\pico\metre} lang, eine bessere Übereinstimmung, als die Bindungsordnung allein
versprechen könnte.
```
Proposed:
```tex
Beide Bindungen sind
\SI{\val{s193-re-n2p}}{\pico\metre} lang; diese Übereinstimmung ist besser, als die Bindungsordnung allein
versprechen könnte.
```
Reason: trailing evaluative apposition after the predicate.

**F97** · Where: ch19_03.tex:333–336 · Severity: should-fix · Pattern: D
Now:
```tex
Gesucht ist
$D_0(\mathrm{N_2^+})$, die Energie, die nötig ist, um $\mathrm{N_2^+}$ in $\mathrm{N}$ und
$\mathrm{N^+}$ zu spalten, und die Entscheidung, ob das Entfernen des Elektrons die Bindung stärkt
oder schwächt.
```
Proposed:
```tex
Gesucht ist
$D_0(\mathrm{N_2^+})$, die Energie, die nötig ist, um $\mathrm{N_2^+}$ in $\mathrm{N}$ und
$\mathrm{N^+}$ zu spalten. Außerdem ist zu entscheiden, ob das Entfernen des Elektrons die Bindung stärkt
oder schwächt.
```
Reason: "Gesucht ist … die Entscheidung" renders "Find … and decide" as a sought quantity.

**F98** · Where: ch19_03.tex:360–361 · Severity: suggestion · Pattern: B
Now:
```tex
und seine Bindung ist länger, \SI{\val{s193-re-n2p}}{\pico\metre} gegenüber
\SI{\val{s193-re-n2}}{\pico\metre}.
```
Proposed:
```tex
und seine Bindung ist mit \SI{\val{s193-re-n2p}}{\pico\metre} länger als die des Moleküls mit
\SI{\val{s193-re-n2}}{\pico\metre}.
```
Reason: two values after the predicate, joined only by "gegenüber".

**F99** · Where: ch19_03.tex:362–363 · Severity: suggestion · Pattern: F
Now:
```tex
Warum $I(\mathrm{N})$ addiert
und $I(\mathrm{N_2})$ abgezogen wird, wird klar, wenn wir dem Elektron folgen.
```
Proposed:
```tex
Warum $I(\mathrm{N})$ addiert
und $I(\mathrm{N_2})$ abgezogen wird, zeigt sich, wenn wir dem Elektron folgen.
```
Reason: "wird, wird" back to back.

**F100** · Where: ch19_03.tex:378–379 · Severity: suggestion · Pattern: B
Now:
```tex
im Molekül weniger fest
gebunden ist als im Atom, $I(\mathrm{O_2})<I(\mathrm{O})$.
```
Proposed:
```tex
im Molekül weniger fest
gebunden ist als im Atom ($I(\mathrm{O_2})<I(\mathrm{O})$).
```
Reason: the formula trails after the verb without a word to attach it.

**F101** · Where: ch19_03.tex:393–396 · Severity: suggestion · Pattern: B
Now:
```tex
  E_\mathrm{k}=h\nu-I,
  \label{eq-ch19-dia-pes}
\end{equation}
das photoelektrische Gesetz für ein Metall, mit der Ionisierungsenergie anstelle der Austrittsarbeit.
```
Proposed:
```tex
  E_\mathrm{k}=h\nu-I.
  \label{eq-ch19-dia-pes}
\end{equation}
Das ist das photoelektrische Gesetz für ein Metall, mit der Ionisierungsenergie anstelle der Austrittsarbeit.
```
Reason: after a sentence of about 40 words the apposition below the display has no visible noun.

**F102** · Where: ch19_03.tex:399–401 · Severity: should-fix · Pattern: C
Now:
```tex
im Orbitalbild wird jede Bande nach dem Orbital benannt, das das Elektron verloren
hat, und die Energie, die nötig ist, um ein Elektron aus einem Orbital zu entfernen, misst, wie fest
das Orbital es hält.
```
Proposed:
```tex
im Orbitalbild wird jede Bande nach dem Orbital benannt, aus dem das Elektron
stammt. Die Energie, die nötig ist, um ein Elektron aus einem Orbital zu entfernen, misst, wie fest
das Orbital es hält.
```
Reason: in "das das Elektron verloren hat" both nouns are neuter, so the electron can be read as losing the orbital.

**F103** · Where: ch19_03.tex:411 · Severity: should-fix · Pattern: C
Now:
```tex
benannt nach dem Orbital, das das Elektron verloren hat; es ist aus
```
Proposed:
```tex
benannt nach dem Orbital, aus dem das Elektron stammt; es ist aus
```
Reason: as F102, in the caption of `fig-ch19-dia-pes`.

**F104** · Where: ch19_03.tex:426–428 · Severity: suggestion · Pattern: E
Now:
```tex
Folglich liegt
$3\sigma_\mathrm{g}$ über $1\pi_\mathrm{u}$, in der gemischten Reihenfolge von
Abbildung~\ref{fig-ch19-dia-mo}.
```
Proposed:
```tex
Folglich liegt
$3\sigma_\mathrm{g}$ über $1\pi_\mathrm{u}$, wie in der gemischten Reihenfolge von
Abbildung~\ref{fig-ch19-dia-mo}.
```
Reason: the trailing phrase reads as a second location rather than as a comparison.

**F105** · Where: ch19_03.tex:435–436 · Severity: suggestion · Pattern: B
Now:
```tex
wird sie sogar
kürzer, \SI{\val{s193-re-n2p-B}}{\pico\metre}.
```
Proposed:
```tex
verkürzt sie sich sogar
auf \SI{\val{s193-re-n2p-B}}{\pico\metre}.
```
Reason: the value trails after the predicate.

**F106** · Where: ch19_03.tex:437–438 · Severity: suggestion · Pattern: B
Now:
```tex
gemacht, eine feinere Unterscheidung, als die
Bindungsordnung aus Gl.~\ref{eq-ch19-dia-order} trifft.
```
Proposed:
```tex
gemacht. Diese Unterscheidung ist feiner, als die
Bindungsordnung aus Gl.~\ref{eq-ch19-dia-order} sie trifft.
```
Reason: evaluative apposition after the verb, with an object-less "trifft".

**F107** · Where: ch19_03.tex:440 · Severity: should-fix · Pattern: B
Now:
```tex
liegt die erste Ionisierungsenergie, \SI{\val{s193-pes-o2-1pg}}{\electronvolt},
```
Proposed:
```tex
liegt die erste Ionisierungsenergie mit \SI{\val{s193-pes-o2-1pg}}{\electronvolt}
```
Reason: value apposition between subject and the rest of the clause (P3).

**F108** · Where: ch19_03.tex:447–449 · Severity: should-fix · Pattern: E
Now:
```tex
Folglich liegt $3\sigma_\mathrm{g}$ in $\mathrm{O_2}$ unter
$1\pi_\mathrm{u}$, in der ungemischten Reihenfolge von Abbildung~\ref{fig-ch19-dia-mo}, jetzt
gemessen.
```
Proposed:
```tex
Folglich liegt $3\sigma_\mathrm{g}$ in $\mathrm{O_2}$ unter
$1\pi_\mathrm{u}$; die ungemischte Reihenfolge von Abbildung~\ref{fig-ch19-dia-mo} ist damit
durch Messung belegt.
```
Reason: "…, jetzt gemessen." is an English verbless tail that German cannot attach.

**F109** · Where: ch19_03.tex:457 · Severity: should-fix · Pattern: C
Now:
```tex
sie verwandeln sie in einen Satz von Energien, die sich mit Licht messen lassen.
```
Proposed:
```tex
aus ihr wird ein Satz von Energien, die sich mit Licht messen lassen.
```
Reason: "sie verwandeln sie" — two pronouns of the same form for spectra and ladder.

### ch19_04.tex

**F110** · Where: ch19_04.tex:17–19 · Severity: suggestion · Pattern: E
Now:
```tex
so hat das bindende Orbital
mehr vom Charakter des tieferen, und die beiden Elektronen darin halten sich länger an diesem
Atom auf.
```
Proposed:
```tex
so hat das bindende Orbital
mehr vom Charakter des tieferen Atomorbitals, und die beiden Elektronen darin halten sich länger an dessen
Atom auf.
```
Reason: "an diesem Atom" has no antecedent; only orbitals have been named.

**F111** · Where: ch19_04.tex:25–27 · Severity: suggestion · Pattern: B
Now:
```tex
Ein
\term{heteronukleares zweiatomiges Molekül}, eines aus zwei verschiedenen Atomen wie HF, verbindet
zwei Atomorbitale
```
Proposed:
```tex
Ein
\term{heteronukleares zweiatomiges Molekül} besteht aus zwei verschiedenen Atomen, wie HF; es verbindet
zwei Atomorbitale
```
Reason: the definition sits as an apposition between subject and verb.

**F112** · Where: ch19_04.tex:28–29 · Severity: suggestion · Pattern: C
Now:
```tex
Abbildung~\ref{fig-ch19-pol-levels} zeigt das Ergebnis für HF, das dieser
Unterabschnitt herleitet.
```
Proposed:
```tex
Abbildung~\ref{fig-ch19-pol-levels} zeigt für HF das Ergebnis, das dieser
Unterabschnitt herleitet.
```
Reason: "das" can point to HF (das HF) as well as to "Ergebnis".

**F113** · Where: ch19_04.tex:46–47 · Severity: suggestion · Pattern: B
Now:
```tex
dessen Orbital tiefer liegt,
$\alpha_\mathrm{B}<\alpha_\mathrm{A}$; in HF
```
Proposed:
```tex
dessen Orbital tiefer liegt
($\alpha_\mathrm{B}<\alpha_\mathrm{A}$); in HF
```
Reason: the formula trails after the verb without a word to attach it.

**F114** · Where: ch19_04.tex:86–87 · Severity: suggestion · Pattern: F
Now:
```tex
und die übliche Buchführung teilt ihn zu
gleichen Teilen auf beide auf, eine Konvention, kein Ergebnis.
```
Proposed:
```tex
und die übliche Buchführung verteilt ihn zu
gleichen Teilen auf beide. Das ist eine Konvention, kein Ergebnis.
```
Reason: "teilt … zu gleichen Teilen … auf" repeats the stem; the evaluative apposition trails.

**F115** · Where: ch19_04.tex:91–93 · Severity: suggestion · Pattern: B
Now:
```tex
Um die Rechnung kurz zu halten, schreiben wir
$W=\tfrac{1}{2}(\Delta\alpha^2+4\beta^2)^{1/2}$, die halbe Quadratwurzel aus
Gl.~\ref{eq-ch19-pol-levels}, eine Abkürzung, die nur in dieser Herleitung vorkommt.
```
Proposed:
```tex
Um die Rechnung kurz zu halten, führen wir für die halbe Quadratwurzel aus
Gl.~\ref{eq-ch19-pol-levels} die Abkürzung
$W=\tfrac{1}{2}(\Delta\alpha^2+4\beta^2)^{1/2}$ ein; sie kommt nur in dieser Herleitung vor.
```
Reason: two stacked appositions after the formula.

**F116** · Where: ch19_04.tex:150–151 · Severity: suggestion · Pattern: B
Now:
```tex
und
die Energie, die das Teilen einbringt, $\tfrac{\beta^2}{\Delta\alpha}$, wird klein.
```
Proposed:
```tex
und
die Energie $\tfrac{\beta^2}{\Delta\alpha}$, die das Teilen einbringt, wird klein.
```
Reason: the formula naming the energy stands after the relative clause instead of after its noun (§3c).

**F117** · Where: ch19_04.tex:152–153 · Severity: should-fix · Pattern: C
Now:
```tex
sondern der Anziehung zwischen den Ionen, die sie
gebildet hat.
```
Proposed:
```tex
sondern der Anziehung zwischen den Ionen, die bei ihrer
Bildung entstanden sind.
```
Reason: "die sie gebildet hat" can be read with "die" as subject (the attraction formed the bond).

**F118** · Where: ch19_04.tex:157–158 · Severity: should-fix · Pattern: B
Now:
```tex
bleiben als freie Elektronenpaare am Fluor, das
gestrichelte Niveau in Abbildung~\ref{fig-ch19-pol-levels}.
```
Proposed:
```tex
bleiben als freie Elektronenpaare am Fluor (das
gestrichelte Niveau in Abbildung~\ref{fig-ch19-pol-levels}).
```
Reason: ", das gestrichelte Niveau" first reads as a relative clause on "Fluor".

**F119** · Where: ch19_04.tex:161–163 · Severity: should-fix · Pattern: B
Now:
```tex
Ein Elektron daraus zu entfernen, kostet
\SI{\val{s194-ie-hf}}{\electronvolt} (Photoelektronendaten), nur
\SI{\val{s194-ie-hf-gap}}{\electronvolt} weniger als
```
Proposed:
```tex
Ein Elektron daraus zu entfernen, kostet
\SI{\val{s194-ie-hf}}{\electronvolt} (Photoelektronendaten). Das sind nur
\SI{\val{s194-ie-hf-gap}}{\electronvolt} weniger als
```
Reason: a value apposition, a relative clause and a wie-clause all trail after the first value.

**F120** · Where: ch19_04.tex:169–171 · Severity: should-fix · Pattern: C
Now:
```tex
und eine naheliegende Wahl für das Modell setzt es gleich der negativen
Energie, die nötig ist, um dieses Elektron zu entfernen. Ein Elektron, das das Atom mit einem Nachbarn
teilt, gehört aber teilweise auch dem Nachbarn.
```
Proposed:
```tex
und im Modell liegt es nahe, das Integral gleich der negativen
Energie zu setzen, die nötig ist, um dieses Elektron zu entfernen. Teilt das Atom ein Elektron mit einem Nachbarn,
so gehört dieses Elektron aber teilweise auch dem Nachbarn.
```
Reason: "eine Wahl … setzt es gleich" makes a choice the agent; in "das das Atom … teilt" either neuter noun can be the subject.

**F121** · Where: ch19_04.tex:178–179 · Severity: should-fix · Pattern: E
Now:
```tex
Das Erste misst die Ionisierungsenergie $I$, deren
Trends
```
Proposed:
```tex
Das Erste wird durch die Ionisierungsenergie $I$ gemessen, deren
Trends
```
Reason: a German reader takes "Das Erste" as subject: "the first measures the ionization energy".

**F122** · Where: ch19_04.tex:180–181 · Severity: suggestion · Pattern: B
Now:
```tex
wenn ein gasförmiges Atom ein
Elektron aufnimmt, $\mathrm{X(g)}+\mathrm{e^-}\rightarrow\mathrm{X^-(g)}$.
```
Proposed:
```tex
wenn ein gasförmiges Atom ein
Elektron aufnimmt ($\mathrm{X(g)}+\mathrm{e^-}\rightarrow\mathrm{X^-(g)}$).
```
Reason: the reaction equation trails after the verb without a word to attach it.

**F123** · Where: ch19_04.tex:183–184 · Severity: suggestion · Pattern: C
Now:
```tex
schlug Mulliken eine Skala aus beiden Größen
vor, und die \term{Mulliken-Elektronegativität} eines Atoms ist in ihrer üblichen Form ihr Mittelwert,
```
Proposed:
```tex
schlug Mulliken eine Skala aus beiden Größen
vor. In ihrer üblichen Form ist die \term{Mulliken-Elektronegativität} eines Atoms der Mittelwert der beiden,
```
Reason: "ihrer … ihr" point to different nouns (the electronegativity, the two quantities).

**F124** · Where: ch19_04.tex:191–193 · Severity: suggestion · Pattern: B
Now:
```tex
$\alpha_\mathrm{X}=-\chi_\mathrm{M}(\mathrm{X})$, eine Wahl für das Modell, die jedes Valenzniveau in
die Mitte zwischen die Energien des Elektrons im neutralen Atom und des zusätzlichen Elektrons im
Anion legt.
```
Proposed:
```tex
$\alpha_\mathrm{X}=-\chi_\mathrm{M}(\mathrm{X})$. Diese Wahl für das Modell legt jedes Valenzniveau in
die Mitte zwischen die Energien des Elektrons im neutralen Atom und des zusätzlichen Elektrons im
Anion.
```
Reason: apposition with a 25-word relative clause after the formula.

**F125** · Where: ch19_04.tex:225–227 · Severity: should-fix · Pattern: B
Now:
```tex
setzt aber bei der Aufnahme eines Elektrons weit mehr frei,
\SI{\val{s194-ea-Cl}}{\electronvolt} gegenüber \SI{\val{s194-ea-H}}{\electronvolt}, und die
Elektronenaffinität hebt es über den Wasserstoff.
```
Proposed:
```tex
setzt aber bei der Aufnahme eines Elektrons weit mehr frei
(\SI{\val{s194-ea-Cl}}{\electronvolt} gegenüber \SI{\val{s194-ea-H}}{\electronvolt}); die
Elektronenaffinität hebt es über den Wasserstoff.
```
Reason: two values after the verb particle, then a new main clause joined by ", und".

**F126** · Where: ch19_04.tex:260–261 · Severity: suggestion · Pattern: B
Now:
```tex
je eine halbe Bindung
bricht und eine H-F-Bindung knüpft, die Buchführung aus Abschnitt~\ref{sec-ch03-formation}.
```
Proposed:
```tex
je eine halbe Bindung
bricht und eine H-F-Bindung knüpft (die Buchführung aus Abschnitt~\ref{sec-ch03-formation}).
```
Reason: trailing apposition with no noun to attach to.

**F127** · Where: ch19_04.tex:395 · Severity: suggestion · Pattern: B
Now:
```tex
$\mu=\delta\mu_\mathrm{ion}=\val{s194-mod-mu}\ \mathrm{D}$, gegenüber gemessenen $\val{s194-mu-hcl}\ \mathrm{D}$.
```
Proposed:
```tex
$\mu=\delta\mu_\mathrm{ion}=\val{s194-mod-mu}\ \mathrm{D}$; gemessen sind $\val{s194-mu-hcl}\ \mathrm{D}$.
```
Reason: "gegenüber gemessenen" tail after the result.

**F128** · Where: ch19_04.tex:293–295 · Severity: should-fix · Pattern: B
Now:
```tex
wobei $R$ die Bindungslänge ist, das $R_\mathrm{e}$ aus Abschnitt~\ref{sec-ch19-pairbond}, und
$\mu_\mathrm{ion}$ der \term{ionische Grenzfall}, der Dipol für ein ganzes Elektron, das von einem
Atom zum anderen übertragen ist ($\delta=1$).
```
Proposed:
```tex
wobei $R$ die Bindungslänge ist (das $R_\mathrm{e}$ aus Abschnitt~\ref{sec-ch19-pairbond}) und
$\mu_\mathrm{ion}$ der \term{ionische Grenzfall}: der Dipol für ein ganzes Elektron, das von einem
Atom zum anderen übertragen ist ($\delta=1$).
```
Reason: three stacked appositions; the second subject μ_ion has lost its shared "ist".

**F129** · Where: ch19_04.tex:297–299 · Severity: suggestion · Pattern: B
Now:
```tex
und man gibt sie in der Einheit
\term{Debye}, D, an, mit
$1\ \mathrm{D}=
```
Proposed:
```tex
und man gibt sie in der Einheit
\term{Debye} (D) an; dabei ist
$1\ \mathrm{D}=
```
Reason: ", D, an, mit" stacks the symbol and a "mit"-tail around the verb particle.

**F130** · Where: ch19_04.tex:308–310 · Severity: suggestion · Pattern: A
Now:
```tex
weil die Elektronen eines Moleküls eine zusammenhängende
Wolke bilden und keine zwei Punktladungen, und derselbe Dipol auch von einer kleineren Ladung
herrühren könnte, die weiter verschoben ist.
```
Proposed:
```tex
weil die Elektronen eines Moleküls eine zusammenhängende
Wolke bilden und keine zwei Punktladungen. Zudem könnte derselbe Dipol auch von einer kleineren,
weiter verschobenen Ladung herrühren.
```
Reason: the second reason joins the weil-clause through ", und" after a negated object.

**F131** · Where: ch19_04.tex:326–327 · Severity: should-fix · Pattern: E
Now:
```tex
Die Halogenwasserstoffe fallen von
\val{s194-pct-hf}\,\% bei HF
```
Proposed:
```tex
Bei den Halogenwasserstoffen fällt der Anteil von
\val{s194-pct-hf}\,\% bei HF
```
Reason: "Die Halogenwasserstoffe fallen" makes the molecules fall.

**F132** · Where: ch19_04.tex:412–414 · Severity: suggestion · Pattern: E
Now:
```tex
Sauerstoff ist elektronegativer als Kohlenstoff, um
\SI{\val{s194-dchi-co}}{\electronvolt} auf Mullikens Skala (Tabelle~\ref{tab-ch19-pol-chi}) und
ebenso auf der Pauling-Skala der allgemeinen Chemie.
```
Proposed:
```tex
Sauerstoff ist elektronegativer als Kohlenstoff, auf
Mullikens Skala um \SI{\val{s194-dchi-co}}{\electronvolt} (Tabelle~\ref{tab-ch19-pol-chi}) und
ebenso auf der Pauling-Skala der allgemeinen Chemie.
```
Reason: the amount comes before the scale it belongs to, so "ebenso auf der Pauling-Skala" seems to claim the same amount there.

**F133** · Where: ch19_04.tex:414–415 · Severity: suggestion · Pattern: B
Now:
```tex
Doch der gemessene Dipol von CO beträgt nur
$\val{s194-mu-co}\ \mathrm{D}$, \val{s194-pct-co}\,\% seines ionischen Grenzfalls, und sein negatives
```
Proposed:
```tex
Doch der gemessene Dipol von CO beträgt nur
$\val{s194-mu-co}\ \mathrm{D}$ (\val{s194-pct-co}\,\% seines ionischen Grenzfalls), und sein negatives
```
Reason: two values side by side separated only by a comma.

**F134** · Where: ch19_04.tex:426–428 · Severity: suggestion · Pattern: B
Now:
```tex
Seine Dissoziationsenergie,
$D_0(\mathrm{CO})=\SI{\val{s194-D0-CO}}{\kilo\joule\per\mole}$ (\SI{\val{s194-D0ev-CO}}{\electronvolt}),
übertrifft
```
Proposed:
```tex
Seine Dissoziationsenergie
$D_0(\mathrm{CO})=\SI{\val{s194-D0-CO}}{\kilo\joule\per\mole}$ (\SI{\val{s194-D0ev-CO}}{\electronvolt})
übertrifft
```
Reason: the commas turn the identifying formula into an apposition between subject and verb.

**F135** · Where: ch19_04.tex:434–436 · Severity: should-fix · Pattern: C
Now:
```tex
Ihre
Mulliken-Differenzen, \SI{\val{s194-dchi-nacl}}{\electronvolt} für NaCl und
\SI{\val{s194-dchi-lif}}{\electronvolt} für LiF, rücken sie weit in Richtung des Grenzfalls
```
Proposed:
```tex
Mit
Mulliken-Differenzen von \SI{\val{s194-dchi-nacl}}{\electronvolt} für NaCl und
\SI{\val{s194-dchi-lif}}{\electronvolt} für LiF rücken sie weit in Richtung des Grenzfalls
```
Reason: "Ihre Mulliken-Differenzen … rücken sie": both plural, so either can be the subject; the values sit between subject and verb.

**F136** · Where: ch19_04.tex:460–462 · Severity: should-fix · Pattern: B
Now:
```tex
unter den getrennten Atomen, \val{s194-na-over}\,\% mehr
als die gemessene Dissoziationsenergie $D_0=\SI{\val{s194-D0-NaCl}}{\kilo\joule\per\mole}$
(\SI{\val{s194-D0ev-NaCl}}{\electronvolt}), die auf ein Kilojoule pro Mol gerundet ist, weil die
```
Proposed:
```tex
unter den getrennten Atomen. Das sind \val{s194-na-over}\,\% mehr
als die gemessene Dissoziationsenergie $D_0=\SI{\val{s194-D0-NaCl}}{\kilo\joule\per\mole}$
(\SI{\val{s194-D0ev-NaCl}}{\electronvolt}); sie ist auf ein Kilojoule pro Mol gerundet, weil die
```
Reason: a percentage apposition, a relative clause and a weil-clause all trail after the first result.

**F137** · Where: ch19_04.tex:463–465 · Severity: should-fix · Pattern: C
Now:
```tex
Die
Abstoßung zwischen den besetzten Elektronenschalen der beiden Ionen, die Punktladungen übergehen,
erklärt vermutlich den größten Teil des Unterschieds.
```
Proposed:
```tex
Den
größten Teil des Unterschieds erklärt vermutlich die Abstoßung zwischen den besetzten Elektronenschalen
der beiden Ionen; ein Modell aus Punktladungen übergeht diese Abstoßung.
```
Reason: "die Punktladungen übergehen" reads first as "the ions, which ignore point charges".

**F138** · Where: ch19_04.tex:467–469 · Severity: should-fix · Pattern: A
Now:
```tex
Die Kosten der Übertragung sind
fest, während die Coulomb-Energie wächst, wenn sich die Ionen nähern, und beide gleichen sich beim
Abstand
```
Proposed:
```tex
Die Kosten der Übertragung sind
fest, während die Coulomb-Energie wächst, wenn sich die Ionen nähern. Beide gleichen sich beim
Abstand
```
Reason: ", und beide" after während- and wenn-clauses reads as part of them.

### ch19_01_practice.tex

**F139** · Where: ch19_01_practice.tex:34–35 · Severity: suggestion · Pattern: B
Now:
```tex
geben ihre Richtungen an, $(1,1,1)$
für $\varphi_1$
```
Proposed:
```tex
geben ihre Richtungen an: $(1,1,1)$
für $\varphi_1$
```
Reason: the list of directions trails after the verb particle.

**F140** · Where: ch19_01_practice.tex:39–40 · Severity: suggestion · Pattern: B
Now:
```tex
vergleichen Sie ihn mit dem HCH-Winkel des Methans,
\SI{\val{s191-ang-ch4-2}}{\degree}.}
```
Proposed:
```tex
vergleichen Sie ihn mit dem HCH-Winkel des Methans von
\SI{\val{s191-ang-ch4-2}}{\degree}.}
```
Reason: value apposition at the end of the item.

**F141** · Where: ch19_01_practice.tex:41–42 · Severity: suggestion · Pattern: B
Now:
```tex
Propin, $\mathrm{CH_3{-}C{\equiv}CH}$, ein Brenngas zum
Schweißen und Schneiden, hat C-H-Bindungen
```
Proposed:
```tex
Propin ($\mathrm{CH_3{-}C{\equiv}CH}$) ist ein Brenngas zum
Schweißen und Schneiden. Es hat C-H-Bindungen
```
Reason: formula and descriptive apposition between subject and verb.

**F142** · Where: ch19_01_practice.tex:57–58 · Severity: should-fix · Pattern: B
Now:
```tex
liegt seine
harmonische Nullpunktsenergie, \SI{\val{s191-c1-e0D-harm}}{\kilo\joule\per\mole}, um
```
Proposed:
```tex
liegt seine
harmonische Nullpunktsenergie von \SI{\val{s191-c1-e0D-harm}}{\kilo\joule\per\mole} um
```
Reason: value apposition followed directly by a second value ("…, um X").

**F143** · Where: ch19_01_practice.tex:59–62 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Da beide Moleküle
dieselbe Potentialmulde haben, sagen Sie mit Gl.~\ref{eq-ch19-pai-de} voraus, wie viel mehr Energie
es kostet, $\mathrm{D_2}$ zu spalten als $\mathrm{H_2}$, und welche Dissoziationsenergie
$\mathrm{D_2}$ hat, ausgehend von $D_0(\mathrm{H_2})=\SI{\val{s191-D0-kJ}}{\kilo\joule\per\mole}$.
```
Proposed:
```tex
(a) Beide Moleküle haben
dieselbe Potentialmulde. Sagen Sie mit Gl.~\ref{eq-ch19-pai-de} voraus, wie viel mehr Energie
es kostet, $\mathrm{D_2}$ zu spalten als $\mathrm{H_2}$, und welche Dissoziationsenergie
$\mathrm{D_2}$ hat, wenn $D_0(\mathrm{H_2})=\SI{\val{s191-D0-kJ}}{\kilo\joule\per\mole}$ beträgt.
```
Reason: "ausgehend von" dangles at the end; the da-clause before an imperative is stiff.

### ch19_01_solutions.tex

**F144** · Where: ch19_01_solutions.tex:17–18 · Severity: should-fix · Pattern: C
Now:
```tex
Das liegt im fernen Ultraviolett, das die obere Atmosphäre
absorbiert, lange bevor das Sonnenlicht den Erdboden erreicht.
```
Proposed:
```tex
Das liegt im fernen Ultraviolett; Licht dieses Bereichs wird von der oberen
Atmosphäre absorbiert, lange bevor das Sonnenlicht den Erdboden erreicht.
```
Reason: in "das die obere Atmosphäre absorbiert" the ultraviolet can be read as absorbing the atmosphere.

**F145** · Where: ch19_01_solutions.tex:56–57 · Severity: suggestion · Pattern: B
Now:
```tex
Die C-H-Bindung am endständigen Kohlenstoffatom, mit \val{s191-s-sp}\,\% s-Charakter,
sollte die kürzere sein,
```
Proposed:
```tex
Die C-H-Bindung am endständigen Kohlenstoffatom hat \val{s191-s-sp}\,\% s-Charakter und
sollte die kürzere sein,
```
Reason: a value apposition between subject and verb.

**F146** · Where: ch19_01_solutions.tex:74–75 · Severity: should-fix · Pattern: E
Now:
```tex
und die Frequenz wächst mit
der Quadratwurzel aus der Kraftkonstante, geteilt durch die reduzierte Masse.
```
Proposed:
```tex
und die Frequenz wächst mit
der Quadratwurzel aus dem Quotienten von Kraftkonstante und reduzierter Masse.
```
Reason: ", geteilt durch" leaves open whether the root or the force constant is divided.

**F147** · Where: ch19_01_solutions.tex:96–97 · Severity: suggestion · Pattern: B
Now:
```tex
unter der Nullpunktsenergie aus allen
gemessenen Niveaus, \SI{\val{s191-zpe-cm}}{\per\centi\metre}.)
```
Proposed:
```tex
unter der Nullpunktsenergie von \SI{\val{s191-zpe-cm}}{\per\centi\metre}
aus allen gemessenen Niveaus.)
```
Reason: the value trails after the phrase that qualifies its noun.

**F148** · Where: ch19_01_solutions.tex:98–99 · Severity: suggestion · Pattern: F
Now:
```tex
Multiplizieren mit $N_\mathrm{A}hc$, also
\SI{\val{s191-hcNA}}{\joule\per\mole} für jedes $\mathrm{cm^{-1}}$, ergibt
```
Proposed:
```tex
Multiplizieren mit $N_\mathrm{A}hc$
(\SI{\val{s191-hcNA}}{\joule\per\mole} für jedes $\mathrm{cm^{-1}}$) ergibt
```
Reason: "also … ergibt …, also ist" uses "also" twice in one sentence.

**F149** · Where: ch19_01_solutions.tex:121–122 · Severity: should-fix · Pattern: C
Now:
```tex
vermutlich lässt sie die Elektronen
sich nicht eng genug um die Kerne und zwischen ihnen sammeln.
```
Proposed:
```tex
vermutlich erlaubt die Funktion den Elektronen
nicht, sich eng genug um die Kerne und zwischen ihnen zu sammeln.
```
Reason: "sie" can be the function or the well, and "lässt … sich … sammeln" is hard to parse.

### ch19_02_practice.tex

**F150** · Where: ch19_02_practice.tex:16–17 · Severity: suggestion · Pattern: B
Now:
```tex
(c) Vernachlässigt man die
Überlappung, $S=0$, so werden
```
Proposed:
```tex
(c) Vernachlässigt man die
Überlappung ($S=0$), so werden
```
Reason: formula apposition between object and the so-clause.

**F151** · Where: ch19_02_practice.tex:78–79 · Severity: suggestion · Pattern: E
Now:
```tex
(c) Was folgt aus dem Ergebnis, auf der Ebene der Orbitalenergien,
für zwei Elektronen,
```
Proposed:
```tex
(c) Was folgt aus dem Ergebnis auf der Ebene der Orbitalenergien
für zwei Elektronen,
```
Reason: the commas set off a phrase German integrates; "für zwei Elektronen" then seems detached.

### ch19_02_solutions.tex

**F152** · Where: ch19_02_solutions.tex:126–127 · Severity: should-fix · Pattern: C
Now:
```tex
und die ganze Bindung stammt von der
Verschiebung, die $\beta$ enthält.
```
Proposed:
```tex
und die ganze Bindung stammt von der
Verschiebung, in der $\beta$ steckt.
```
Reason: in "die β enthält" the shift and β can each be read as containing the other.

### ch19_03_practice.tex

**F153** · Where: ch19_03_practice.tex:47–48 · Severity: should-fix · Pattern: B
Now:
```tex
wenn sie vom 1s2p-Singulettniveau in das Grundniveau fallen, \SI{\val{s193-he-ev}}{\electronvolt}
pro Photon.
```
Proposed:
```tex
wenn sie vom 1s2p-Singulettniveau in das Grundniveau fallen; jedes Photon trägt
\SI{\val{s193-he-ev}}{\electronvolt}.
```
Reason: the photon energy trails after the verb with no noun to attach it.

**F154** · Where: ch19_03_practice.tex:69 · Severity: suggestion · Pattern: B
Now:
```tex
ergeben, die Energien aus Abbildung~\ref{fig-ch19-dia-pes}, mit denen man
```
Proposed:
```tex
ergeben, also die Energien aus Abbildung~\ref{fig-ch19-dia-pes}, mit denen man
```
Reason: the apposition after the verb needs a word to tie it to the values.

**F155** · Where: ch19_03_practice.tex:75–78 · Severity: should-fix · Pattern: E
Now:
```tex
Erklären Sie,
warum $\mathrm{O_2}$ und $\mathrm{F_2}$ unter den übrigen liegen, mit dem, was
Abschnitt~\ref{sec-ch19-lcao} darüber gezeigt hat, wie weit ein antibindendes Orbital angehoben wird
im Vergleich damit, wie weit ein bindendes Orbital abgesenkt wird.}
```
Proposed:
```tex
Erklären Sie,
warum $\mathrm{O_2}$ und $\mathrm{F_2}$ unter den übrigen liegen. Nutzen Sie dazu, was
Abschnitt~\ref{sec-ch19-lcao} über den Anstieg eines antibindenden Orbitals im Vergleich zum Abfall
eines bindenden Orbitals gezeigt hat.}
```
Reason: "mit dem, was … darüber gezeigt hat, wie weit … im Vergleich damit, wie weit …" follows the English clause by clause.

### ch19_03_solutions.tex

**F156** · Where: ch19_03_solutions.tex:21–22 · Severity: should-fix · Pattern: B
Now:
```tex
Superoxid hat ein Valenzelektron mehr als $\mathrm{O_2}$,
$(2\sigma_\mathrm{g})^2$
```
Proposed:
```tex
Superoxid hat ein Valenzelektron mehr als $\mathrm{O_2}$ und die Konfiguration
$(2\sigma_\mathrm{g})^2$
```
Reason: the configuration after "als O2," reads as the configuration of O2.

**F157** · Where: ch19_03_solutions.tex:48–50 · Severity: suggestion · Pattern: B
Now:
```tex
Ein Photon mit dieser Energie
hat die Wellenlänge $\lambda=hc/E$, die Beziehung aus Gl.~\ref{eq-ch00-uni-photon} pro Molekül, und
mit
```
Proposed:
```tex
Ein Photon mit dieser Energie
hat nach Gl.~\ref{eq-ch00-uni-photon}, pro Molekül geschrieben, die Wellenlänge $\lambda=hc/E$, und
mit
```
Reason: apposition after the formula, then a new clause with ", und".

**F158** · Where: ch19_03_solutions.tex:74–76 · Severity: should-fix · Pattern: C
Now:
```tex
Nur eine Messung, die die einzelnen Ionenzustände erreicht, wie die in
Abbildung~\ref{fig-ch19-dia-pes}, jeder nach dem Orbital benannt, das das Elektron verloren hat, kann
die beiden Reihenfolgen unterscheiden.
```
Proposed:
```tex
Unterscheiden kann die beiden Reihenfolgen nur eine Messung, welche die einzelnen Ionenzustände
erreicht, wie die in Abbildung~\ref{fig-ch19-dia-pes}; dort ist jeder Zustand nach dem Orbital benannt,
aus dem das Elektron stammt.
```
Reason: three insertions between subject and verb, including the ambiguous "das das Elektron verloren hat" (F102).

**F159** · Where: ch19_03_solutions.tex:106–107 · Severity: suggestion · Pattern: B
Now:
```tex
im Rahmen der Genauigkeit der Ionisierungsenergie, die Werte aus
Abbildung~\ref{fig-ch19-dia-pes}.
```
Proposed:
```tex
im Rahmen der Genauigkeit der Ionisierungsenergie; das sind die Werte aus
Abbildung~\ref{fig-ch19-dia-pes}.
```
Reason: trailing apposition after a long list of values.

**F160** · Where: ch19_03_solutions.tex:124–125 · Severity: should-fix · Pattern: D
Now:
```tex
für sie trägt eine feste
Energie pro Einheit der Bindungsordnung also ungefähr.
```
Proposed:
```tex
für sie gilt eine feste
Energie pro Einheit der Bindungsordnung also ungefähr.
```
Reason: "trägt" renders "works"/"holds up" and has no meaning without an object here.

**F161** · Where: ch19_03_solutions.tex:129–131 · Severity: should-fix · Pattern: A
Now:
```tex
statt sich aufzuheben, und die
Bindungsordnung, die beide als sich aufhebend behandelt, überschätzt Moleküle mit vielen antibindenden
Elektronen.
```
Proposed:
```tex
statt sich aufzuheben. Die
Bindungsordnung behandelt beide als sich aufhebend und überschätzt so Moleküle mit vielen antibindenden
Elektronen.
```
Reason: a 55-word sentence; the relative clause "die beide … behandelt" can be read with "beide" as subject.

### ch19_04_practice.tex

**F162** · Where: ch19_04_practice.tex:7–8 · Severity: suggestion · Pattern: E
Now:
```tex
und sagen Sie mit Gl.~\ref{eq-ch19-pol-coef}, mit demselben $\beta$ für beide, voraus,
welches Molekül die größere Partialladung $\delta$ hat.
```
Proposed:
```tex
und sagen Sie mit Gl.~\ref{eq-ch19-pol-coef} voraus,
welches Molekül die größere Partialladung $\delta$ hat, wenn für beide dasselbe $\beta$ gilt.
```
Reason: two "mit"-phrases in a row before the verb particle.

**F163** · Where: ch19_04_practice.tex:60–63 · Severity: should-fix · Pattern: B
Now:
```tex
(c) Prüfen Sie Gl.~\ref{eq-ch19-pol-coef} mit den Werten von HF im Modell aus
Abschnitt~\ref{sec-ch19-polar}, $\Delta\alpha=\SI{\val{s194-dchi-hf}}{\electronvolt}$ und
$|\beta|=\SI{\val{s194-beta}}{\electronvolt}$, am Wert $c_\mathrm{F}^2$ aus
Beispiel~\ref{ex-ch19-pol-hf}.}
```
Proposed:
```tex
(c) Prüfen Sie Gl.~\ref{eq-ch19-pol-coef} am Wert $c_\mathrm{F}^2$ aus
Beispiel~\ref{ex-ch19-pol-hf}. Verwenden Sie die Werte von HF im Modell aus
Abschnitt~\ref{sec-ch19-polar}, $\Delta\alpha=\SI{\val{s194-dchi-hf}}{\electronvolt}$ und
$|\beta|=\SI{\val{s194-beta}}{\electronvolt}$.}
```
Reason: "mit …, Werte, am Wert" — two prepositional objects with values in between; the reader loses what is checked against what.

**F164** · Where: ch19_04_practice.tex:65–67 · Severity: suggestion · Pattern: B
Now:
```tex
(a) Passen Sie
$|\beta|$ an die Partialladung von HCl an, $\delta=\val{s194-yt-delta}$, mit
$\Delta\alpha=\SI{\val{s194-dchi-hcl}}{\electronvolt}$.
```
Proposed:
```tex
(a) Passen Sie
$|\beta|$ an die Partialladung $\delta=\val{s194-yt-delta}$ von HCl an; dabei ist
$\Delta\alpha=\SI{\val{s194-dchi-hcl}}{\electronvolt}$.
```
Reason: the value that identifies the partial charge trails after the verb particle (§3c).

**F165** · Where: ch19_04_practice.tex:69–70 · Severity: suggestion · Pattern: D
Now:
```tex
(c) Was sagen die beiden Anpassungen zusammen darüber, einen Wert von $\beta$ von einer Bindung auf
eine andere zu übertragen?}
```
Proposed:
```tex
(c) Was sagen die beiden Anpassungen zusammen darüber aus, ob sich ein Wert von $\beta$ von einer Bindung auf
eine andere übertragen lässt?}
```
Reason: "sagen … darüber, … zu übertragen" lacks "aus" and renders "about transferring".

### ch19_04_solutions.tex

**F166** · Where: ch19_04_solutions.tex:8–9 · Severity: suggestion · Pattern: E
Now:
```tex
NaH hat
die größere Differenz, um \SI{\val{s194-p-hyd-diff}}{\electronvolt}.
```
Proposed:
```tex
Bei NaH ist
die Differenz um \SI{\val{s194-p-hyd-diff}}{\electronvolt} größer.
```
Reason: the amount trails after the predicate.

**F167** · Where: ch19_04_solutions.tex:35–36 · Severity: should-fix · Pattern: E
Now:
```tex
Setzt man beide Halogene über den Wasserstoff, wie Mullikens Werte sie einordnen, so
ergeben sie dieselbe Reihenfolge, F, dann Cl, dann H, und passen zu Mullikens Skala.
```
Proposed:
```tex
Setzt man beide Halogene über den Wasserstoff, wie Mullikens Werte sie einordnen, so
ergeben die Quadratwurzeln dieselbe Reihenfolge wie Mullikens Skala: F, dann Cl, dann H.
```
Reason: "so ergeben sie" — "sie" reads as the halogens, not the square roots; the order trails as an apposition.

**F168** · Where: ch19_04_solutions.tex:79–81 · Severity: suggestion · Pattern: D
Now:
```tex
Fast der ganze größere Dipol von KCl
stammt von seiner längeren Bindung, und die beiden Salze sind fast gleich ionisch,
\val{s194-pct-kcl}\,\% gegenüber \val{s194-pct-nacl}\,\% des ionischen Grenzfalls.
```
Proposed:
```tex
Der größere Dipol von KCl
geht fast ganz auf seine längere Bindung zurück, und die beiden Salze sind fast gleich ionisch
(\val{s194-pct-kcl}\,\% gegenüber \val{s194-pct-nacl}\,\% des ionischen Grenzfalls).
```
Reason: "Fast der ganze größere Dipol" renders "nearly all of the larger dipole"; values trail after the predicate.

**F169** · Where: ch19_04_solutions.tex:94–95 · Severity: should-fix · Pattern: C
Now:
```tex
Die Ionen sind klein und stehen dicht beieinander,
wo die Abstoßung ihrer besetzten Schalen, die Punktladungen übergehen, vermutlich am meisten ausmacht.
```
Proposed:
```tex
Die Ionen sind klein und stehen dicht beieinander;
dort macht die Abstoßung ihrer besetzten Schalen vermutlich am meisten aus, und ein Modell aus Punktladungen übergeht diese Abstoßung.
```
Reason: as F137: "die Punktladungen übergehen" reads first as "the shells, which ignore point charges".

**F170** · Where: ch19_04_solutions.tex:126–127 · Severity: suggestion · Pattern: B
Now:
```tex
ergibt ein um \val{s194-c-betaratio}\,\% kleineres $|\beta|$ als die Anpassung an HF,
\SI{\val{s194-c-beta2}}{\electronvolt} gegenüber \SI{\val{s194-beta}}{\electronvolt}, und jede
```
Proposed:
```tex
ergibt ein um \val{s194-c-betaratio}\,\% kleineres $|\beta|$ als die Anpassung an HF
(\SI{\val{s194-c-beta2}}{\electronvolt} gegenüber \SI{\val{s194-beta}}{\electronvolt}), und jede
```
Reason: two values as an apposition between the comparison and the next clause.

**F171** · Where: ch19_04_solutions.tex:142–143 · Severity: suggestion · Pattern: E
Now:
```tex
(c) Kalium gibt sein Elektron von den
Atomen hier am leichtesten ab, und Chlor
```
Proposed:
```tex
(c) Von den Atomen hier gibt Kalium sein
Elektron am leichtesten ab, und Chlor
```
Reason: "sein Elektron von den Atomen" first reads as "its electron from the atoms".

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 6 | 15 | 21 |
| B trailing appositions, formulas or values misplaced (§3c) | 24 | 43 | 67 |
| C nested relatives, participle chains, ambiguous relative pronouns | 26 | 5 | 31 |
| D calques | 6 | 6 | 12 |
| E English information order | 16 | 15 | 31 |
| F same stem twice, redundant words | 2 | 3 | 5 |
| G nominal style | 0 | 4 | 4 |
| **Total** | **80** | **91** | **171** |

By file: opener 1; 19.1 36 (F2–F37); 19.2 36 (F38–F73); 19.3 36 (F74–F109); 19.4 29 (F110–F138); practice
items 14; solutions 19.

Paragraphs: 228 units (prose blocks of the four sections and the opener, each figure or table with its caption,
each box, and each practice item and solution counted once; counted by script). 70 contain at least one
should-fix: **30.7 %**. With suggestions, 129 units (56.6 %) carry a flag.

Not flagged on purpose: short "die die" relatives whose verb number settles the subject ("Koeffizienten, die die
Energie … machen"), "die die" relatives whose sense is unmistakable ("Ebene, die die Achse enthält"), the
infinitive style of the worked-example "Vorgehen" steps (only one nominal step is flagged, F19), the long descriptions in
`\figimage` (written for screen readers, clause by clause), locked terms, and the many sentences that are merely
phrased differently from how I would phrase them.

## Verdict

Chapter 19 is correct and terminologically clean German, but it reads more like a translation than Chapter 10 did:
about one paragraph in three has a should-fix. Two faults dominate. The first is the English trailing apposition
of values and formulas (§3c, P4), which strands numbers after the verb in nearly every number-carrying paragraph.
The second is new in kind and frequent here: relative clauses of the form "die die …", "das das …" or
"Kernen, die sie …", where both nouns share gender and number and the reader cannot tell subject from object
(26 should-fix flags, OS's pronoun rule of 2026-11-24). The derivations and Math notes read well; the stiffness
clusters in the narrative prose of 19.2 and 19.3 and in the solutions.

## For OS

Every proposed rewrite was checked against `book/src/ch19_*.tex`; each keeps all statements, conditions, signs and
numbers. Two rewrites rest on my reading of an English pronoun:

1. F30 (19.1, helium): the English "has none to offer" has no noun; I read it as "no unpaired electron" (the
   electron pair needs one from each atom). If OS reads "none" as "no pair", the proposal should say
   "kein Elektron für ein Paar anzubieten".
2. F29 (19.1, swapped term): the English "and it has no counterpart in classical physics" can refer to the rest of
   the bond or to the swapped term; I chose the rest of the bond ("dieser Teil der Bindung"), the subject of the
   English sentence. Both readings are physically true.

Connectives added for clarity that the English carries by word order: "daher" (F46), "zudem" (F130), "allerdings"
(F38, F72), "dadurch" (F31), "damit" (F17, F108), "also" (F154), "so" (F161).
