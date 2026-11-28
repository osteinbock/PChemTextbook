# Language and science flags: German edition, Chapter 12

Checker: German science-and-language checker (fresh reviewer, not the translator; Claude Opus 5.5, model ID
claude-opus-5-5, high effort), 2026-11-22. Role file `translations/de/agents/checker_lang_de.md`.
Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (sections A, C, F, G, H, I
and the Chapter 12 rows of `termwork/english_gloss_candidates.md`), `translations/de/agents/translator_de.md`,
`translations/de/checks/lang_flags.md` (pilot), CLAUDE.md rules 1–4. Compared paragraph by paragraph:
`book/src/ch12_opener.tex`, `ch12_01.tex`, `ch12_01_practice.tex`, `ch12_01_solutions.tex`, `ch12_02.tex`,
`ch12_02_practice.tex`, `ch12_02_solutions.tex` against the same names in `translations/de/src/`; the translator's
`notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`; for consistency `translations/de/src/ch11_01.tex` and
`ch01_02.tex`. Checked from the LaTeX source (no German PDF yet). Figure strings are out of scope (not yet written).

Line numbers refer to the German files in `translations/de/src/`. Severity: **error** (wrong, or reads as wrong
physics), **should-fix** (a native editor would change it), **suggestion** (a clear improvement, editor's choice).

## Mechanical results

A script count over all seven file pairs (comments stripped) gives identical multisets of `\label`, `\ref`, `\val`,
`\begin{…}`, `\practiceitem`, `\challengeitem`, `\solution`, `\figimage`, and equal counts of `\term`, `\step` and
`\subsection`. No `\eqref` in either edition. `\val` order differs only where German word order moves a key by one
place (ch12_01_solutions.tex, Ü12 drag item: `s121-pd-v` after the gap width; ch12_02.tex:238–240: `s122-T25r`
before `s122-w-vmean`); both correct. No „du", no „Sie" in running text, no straight or English quotes, no em dash,
no decimal point outside `\SI`, `\num` and `\val`, no English words left. Percent signs carry the thin space.
The three §3b glosses for Chapter 12 are present once each at the `\term` (flux, random walk, mean square
displacement). Box names follow §5. No German commercial-textbook wording noticed. The word-order trap of the pilot
(two formulas or a formula and a number without a word between them) was not found; the two cases where a word
produces a wrong arithmetic or reading are L5 and L15.

## Free sources consulted (6 searches; absence of a hit is weak evidence)

- de.wikipedia „Viskosität": uses „Newtonsches Viskositätsgesetz" and „Impulsfluss"; „Newtonsches Reibungsgesetz" is
  used by teaching sites (studyflix, Ulm practical). Translator's choice stands.
- de.wikipedia „Isolierglas": „Scheibenzwischenraum (SZR)", „Zweischeiben-Isolierglas", argon as „Füllgas"; no
  „Zweischeibenfenster". (L23)
- de.wikipedia „Synaptischer Spalt": „der … etwa 20–30 nm breite synaptische Spalt". Supports „Spaltbreite".
- „Haftbedingung" occurs in German fluid-mechanics texts with Stokes flow; „Gleitbedingung" was not found in the
  same search (weak evidence). (L14)
- „Irrfahrer": no hit in German lecture notes; they write „Irrfahrt", „Irrflug", „random walk". (L34)

## Flags

### L1
- **Where:** ch12_02.tex:338–339
- **Severity:** error
- **Now:** „auf jedes Molekül entfällt daher ein Volumenanteil $V$ von \SI{\val{s122-se-vmol}}{\nano\metre\cubed}, das Volumen einer Kugel"
- **Proposed:** „auf jedes Molekül entfällt daher ein Volumen $V$ von \SI{\val{s122-se-vmol}}{\nano\metre\cubed}, das Volumen einer Kugel"
- **Reason:** „Volumenanteil" is the IUPAC name of the dimensionless volume fraction φ; a German chemist reads a fraction, not a volume in nm³.

### L2
- **Where:** ch12_02.tex:310–311
- **Severity:** should-fix
- **Now:** „dessen Stärke $k_\mathrm{B}T$ festlegt,"
- **Proposed:** „dessen Stärke durch $k_\mathrm{B}T$ festgelegt ist,"
- **Reason:** Read subject-first, the clause says that the strength sets $k_\mathrm{B}T$, the reverse of the English.

### L3
- **Where:** ch12_02.tex:317–319
- **Severity:** should-fix
- **Now:** „Eine konstante Kraft zieht die Kugel mit einer Driftgeschwindigkeit durch die Flüssigkeit, die gleich der Kraft geteilt durch $6\pi\eta r_\mathrm{A}$ ist;"
- **Proposed:** „Eine konstante Kraft zieht die Kugel durch die Flüssigkeit, und zwar mit einer Driftgeschwindigkeit, die gleich der Kraft geteilt durch $6\pi\eta r_\mathrm{A}$ ist;"
- **Reason:** The relative clause attaches to the nearest feminine noun, „die Flüssigkeit", which then "equals the force divided by 6πηr".

### L4
- **Where:** ch12_01.tex:459–460 (note to Table 12.1)
- **Severity:** should-fix
- **Now:** „wo es um die Diffusion von $\isotope{3}{He}$ in $\isotope{4}{He}$ geht, dessen andere Masse $\rho D/\eta$ erhöht."
- **Proposed:** „wo es um die Diffusion von $\isotope{3}{He}$ in $\isotope{4}{He}$ geht; die andere Masse von $\isotope{3}{He}$ erhöht $\rho D/\eta$."
- **Reason:** „dessen" refers to the last noun, ⁴He; the English means the different mass of the diffusing ³He.

### L5
- **Where:** ch12_01.tex:416–417 (caption of Figure 12.2)
- **Severity:** should-fix
- **Now:** „Die gepunktete Linie hat die Steigung $\frac{1}{2}$ von $\eta\propto T^{1/2}$, die Vorhersage von Gl.~\ref{eq-ch12-flx-eta} für harte Kugeln."
- **Proposed:** „Die gepunktete Linie hat die Steigung $\frac{1}{2}$, die $\eta\propto T^{1/2}$ entspricht, der Vorhersage von Gl.~\ref{eq-ch12-flx-eta} für harte Kugeln."
- **Reason:** Printed, „½ von η ∝ T^1/2" reads as "one half of η". (The English has the same looseness; see the end.)

### L6
- **Where:** ch12_01.tex:233–234
- **Severity:** should-fix
- **Now:** „und sie fällt mit dem Stoßquerschnitt."
- **Proposed:** „und sie nimmt mit wachsendem Stoßquerschnitt ab."
- **Reason:** „fällt mit X" also reads "falls together with X" (as in line 380, „die Reibung fällt mit dem Druck"), which here would be the wrong direction.

### L7
- **Where:** ch12_01.tex:391 and 397
- **Severity:** should-fix
- **Now:** „ist daher eine Gerade der Steigung $\frac{1}{2}$" / „das sind die Steigungen der nahezu geraden Linien in"
- **Proposed:** „ist daher eine Gerade mit der Steigung $\frac{1}{2}$" / „das sind die Steigungen der nahezu geraden Kurven in"
- **Reason:** Term base G locks „Gerade mit der Steigung …" and excludes „gerade Linie".

### L8
- **Where:** ch12_02_practice.tex:44; ch12_02_solutions.tex:75–76
- **Severity:** should-fix
- **Now:** „welcher Bruchteil der Zusammentreffen zwischen" / „Der Bruchteil der Zusammentreffen, die reagieren, ist etwa"
- **Proposed:** „welcher Anteil der Zusammentreffen zwischen" / „Der Anteil der Zusammentreffen, die zur Reaktion führen, ist etwa"
- **Reason:** Term base G: "fraction of molecules" = „Anteil", not „Bruchteil"; and an encounter does not react, it leads to reaction (as the item itself says).

### L9
- **Where:** ch12_02_solutions.tex:170–171 (V12, unequal partners, c)
- **Severity:** should-fix
- **Now:** „dass nur ein kleiner Teil seiner Oberfläche zur Reaktion führt."
- **Proposed:** „dass nur ein kleiner Teil ihrer Oberfläche zur Reaktion führt."
- **Reason:** The antecedent is „Carboanhydrase II", feminine.

### L10
- **Where:** ch12_02.tex:466–467
- **Severity:** should-fix
- **Now:** „ist \val{s122-hoh-ratio}-mal so groß wie $k_\mathrm{d}$."
- **Proposed:** „verläuft \val{s122-hoh-ratio}-mal so schnell, wie es $k_\mathrm{d}$ entspricht."
- **Reason:** The subject is „Die Rekombination"; a reaction is not „groß". The English says "runs … times faster than k_d".

### L11
- **Where:** ch12_02.tex:394–395
- **Severity:** should-fix
- **Now:** „Ein größeres Ziel gewinnt daher proportional zu seinem Radius, nicht zu seiner Fläche."
- **Proposed:** „Der Strom zu einem größeren Ziel wächst daher proportional zu seinem Radius, nicht zu seiner Fläche."
- **Reason:** „gewinnt" without an object says nothing in German; what grows is the flow into the target.

### L12
- **Where:** ch12_02.tex:89–92 (Derivation 12.2)
- **Severity:** should-fix
- **Now:** „tritt B durch die Fläche bei $x$ mit der Geschwindigkeit $AJ_\mathrm{B}(x)$ ein und durch die Fläche bei $x+\Delta x$ mit der Geschwindigkeit $AJ_\mathrm{B}(x+\Delta x)$ aus. Es wird kein B gebildet oder vernichtet, also ändert sich die Stoffmenge in der Schicht mit der Differenz der beiden Geschwindigkeiten,"
- **Proposed:** „tritt durch die Fläche bei $x$ pro Zeiteinheit die Stoffmenge $AJ_\mathrm{B}(x)$ an B ein und durch die Fläche bei $x+\Delta x$ die Stoffmenge $AJ_\mathrm{B}(x+\Delta x)$ aus. Es wird kein B gebildet oder vernichtet, also ändert sich die Stoffmenge in der Schicht pro Zeiteinheit um die Differenz der beiden Ströme,"
- **Reason:** "rate" here is an amount per time; „Geschwindigkeit" of a quantity in mol s⁻¹ reads as a velocity.

### L13
- **Where:** ch12_02.tex:125–129
- **Severity:** should-fix
- **Now:** „Zur Zeit $t=0$ werde eine dünne Schicht B quer über die Ebene $x=0$ einer Säule ruhender Flüssigkeit gebracht, die so lang ist, dass ihre Enden keine Rolle spielen, zum Beispiel etwas gelöster Sauerstoff, der quer über ein Rohr mit Wasser freigesetzt wird. Die Moleküle breiten sich nach beiden Seiten aus, und die Lösung des zweiten Fickschen Gesetzes für diesen Anfang,"
- **Proposed:** „Zur Zeit $t=0$ werde eine dünne Schicht B in der Ebene $x=0$ einer Säule ruhender Flüssigkeit aufgebracht, die so lang ist, dass ihre Enden keine Rolle spielen, zum Beispiel etwas gelöster Sauerstoff, der über den ganzen Querschnitt eines Rohrs mit Wasser freigesetzt wird. Die Moleküle breiten sich nach beiden Seiten aus, und die Lösung des zweiten Fickschen Gesetzes für diese Anfangsbedingung,"
- **Reason:** „quer über … gebracht / freigesetzt" are calques of "across"; „für diesen Anfang" is a calque of "for this start" (German: Anfangsbedingung).

### L14
- **Where:** ch12_02.tex:346, 348, 477, 478 (translator's note 5)
- **Severity:** should-fix
- **Now:** „Die Form für Gleiten passt also besser zu Wasser als die Form für Haften," / „ist die Form für Haften der übliche Weg" / „Stokes-Einstein-Beziehung für Haften und" / „die Form für Gleiten, die besser"
- **Proposed:** „Die Form mit Gleitbedingung passt also besser zu Wasser als die Form mit Haftbedingung," / „ist die Form mit Haftbedingung der übliche Weg" / „Stokes-Einstein-Beziehung mit Haftbedingung und" / „die Form mit Gleitbedingung, die besser"
- **Reason:** „Form für Haften" is not German usage; fluid mechanics names the boundary condition (Haftbedingung is attested; Gleitbedingung not found, see "for OS").

### L15
- **Where:** ch12_01_solutions.tex:26–28 (Ü12, viscometer, a)
- **Severity:** should-fix
- **Now:** „Die Geschwindigkeit steigt über den Spalt von $\val{s121-pd-L-m-m}\times10^{\val{s121-pd-L-m-e}}\ \mathrm{m}$ von null auf \SI{\val{s121-pd-v}}{\metre\per\second}, also ist"
- **Proposed:** „Über den Spalt der Breite $\val{s121-pd-L-m-m}\times10^{\val{s121-pd-L-m-e}}\ \mathrm{m}$ steigt die Geschwindigkeit von null auf \SI{\val{s121-pd-v}}{\metre\per\second}, also ist"
- **Reason:** „steigt … von 1,0 × 10⁻³ m von null auf" puts two „von" phrases in a row; the first reads as the starting value.

## Suggestions

### L16
- **Where:** ch12_01.tex:16–18
- **Severity:** suggestion
- **Now:** „Alle drei Vorgänge folgen einem Muster, einem Strom, der der Steilheit eines Gradienten proportional ist, und sie haben eine gemeinsame molekulare Ursache."
- **Proposed:** „Alle drei Vorgänge folgen demselben Muster, einem Strom proportional zur Steilheit eines Gradienten, und sie haben eine gemeinsame molekulare Ursache."
- **Reason:** "one pattern" means the same pattern; „der der" is avoidable.

### L17
- **Where:** ch12_01.tex:81–82
- **Severity:** suggestion
- **Now:** „gibt man bequem in Mikropascalsekunden an"
- **Proposed:** „gibt man zweckmäßig in Mikropascalsekunden an"
- **Reason:** „bequem" is a calque of "conveniently".

### L18
- **Where:** ch12_01.tex:127 and 160
- **Severity:** suggestion
- **Now:** „Die Netto-Stromdichte"
- **Proposed:** „Die Nettostromdichte"
- **Reason:** Line 27 writes „Nettostrom", ch12_02.tex:228 „Nettofortschritt"; one form.

### L19
- **Where:** ch12_01.tex:115
- **Severity:** suggestion
- **Now:** „das den Strom bergab schickt"
- **Proposed:** „das den Strom das Gefälle hinab schickt"
- **Reason:** „bergab" is the literal "downhill"; line 90 already says „das Geschwindigkeitsgefälle hinab".

### L20
- **Where:** ch12_01.tex:384
- **Severity:** suggestion
- **Now:** „Die Abhängigkeit von der Temperatur ist ein härterer Test,"
- **Proposed:** „Die Abhängigkeit von der Temperatur ist eine strengere Prüfung,"
- **Reason:** „härterer Test" is colloquial English-flavored German.

### L21
- **Where:** ch12_01.tex:425
- **Severity:** suggestion
- **Now:** „Das Abklingen biegt auch die Kurven von Argon und Stickstoff leicht;"
- **Proposed:** „Das Abklingen krümmt auch die Kurven von Argon und Stickstoff leicht;"
- **Reason:** One „krümmt" a curve in a diagram.

### L22
- **Where:** ch12_01.tex:456–457 (note to Table 12.1)
- **Severity:** suggestion
- **Now:** „innerhalb ihrer gemeinsamen angegebenen Unsicherheiten"
- **Proposed:** „innerhalb ihrer kombinierten angegebenen Unsicherheiten"
- **Reason:** "combined uncertainty" is „kombinierte Unsicherheit" in German metrology; „gemeinsam" suggests a shared uncertainty.

### L23
- **Where:** ch12_01.tex:245 (In practice box); terms_new.md "double-pane window"
- **Severity:** suggestion
- **Now:** „Betrachten wir ein Zweischeibenfenster, dessen Zwischenraum statt mit Luft mit Argon gefüllt ist."
- **Proposed:** „Betrachten wir ein Fenster aus Zweischeiben-Isolierglas, dessen Scheibenzwischenraum statt mit Luft mit Argon gefüllt ist."
- **Reason:** The German trade and Wikipedia terms are „Zweischeiben-Isolierglas" and „Scheibenzwischenraum"; „Zweischeibenfenster" was not found.

### L24
- **Where:** ch12_01_practice.tex:44–46 (Ü12, hot nitrogen, b)
- **Severity:** suggestion
- **Now:** „(b) Sagen Sie sie mit $\eta\propto T^{\val{s121-exp-n2}}$ voraus, der Anpassung aus Abbildung~\ref{fig-ch12-flx-temp}."
- **Proposed:** „(b) Sagen Sie sie mit $\eta\propto T^{\val{s121-exp-n2}}$ voraus, also mit der Anpassung aus Abbildung~\ref{fig-ch12-flx-temp}."
- **Reason:** The bare apposition has to reach back across the separable verb (as pilot L39).

### L25
- **Where:** ch12_01_practice.tex:86–87; ch12_01_solutions.tex:164
- **Severity:** suggestion
- **Now:** „gleich dem Spalt?" / „viel kürzer ist als der Spalt."
- **Proposed:** „gleich der Spaltbreite?" / „viel kürzer ist als die Spaltbreite."
- **Reason:** A length equals a width, not a gap.

### L26
- **Where:** ch12_01_practice.tex:72–73 (V12, ratios, b)
- **Severity:** suggestion
- **Now:** „bei einem beliebigen gemeinsamen Druck genommen werden dürfen."
- **Proposed:** „bei einem beliebigen gemeinsamen Druck eingesetzt werden dürfen."
- **Reason:** „genommen" is a calque of "taken at".

### L27
- **Where:** ch12_02.tex:70, 320, 381
- **Severity:** suggestion
- **Now:** „transportiert B stetig vom hohen" / „die einem stetigen Zug Widerstand leistet" / „es stellt sich ein stetiger Strom von A auf B zu ein"
- **Proposed:** „transportiert B gleichmäßig vom hohen" / „die einem gleichmäßigen Zug Widerstand leistet" / „es stellt sich ein stationärer Strom von A auf B zu ein"
- **Reason:** In a chapter full of derivatives, „stetig" reads as "continuous"; the term base renders steady state as „stationär".

### L28
- **Where:** ch12_02.tex:213, 225, 249; ch12_02_practice.tex:72; ch12_02_solutions.tex:131, 143–144
- **Severity:** suggestion
- **Now:** „vom Start"
- **Proposed:** „vom Ausgangspunkt"
- **Reason:** „Start" is the start of a race; a displacement is measured from the „Ausgangspunkt".

### L29
- **Where:** ch12_02.tex:248 (Common misconception)
- **Severity:** suggestion
- **Now:** „Die Geschwindigkeit ist echt,"
- **Proposed:** „Die Geschwindigkeit ist tatsächlich so hoch,"
- **Reason:** „echt" is colloquial here.

### L30
- **Where:** ch12_02.tex:252–253
- **Severity:** suggestion
- **Now:** „für eine Strecke von zellgroßen \SI{\val{s122-cell-um}}{\micro\metre}"
- **Proposed:** „für eine zellgroße Strecke von \SI{\val{s122-cell-um}}{\micro\metre}"
- **Reason:** The adjective belongs to the distance, not to the unit.

### L31
- **Where:** ch12_02.tex:257–258
- **Severity:** suggestion
- **Now:** „rund das $10^{\val{s122-o2-path-e}}$-Fache des Abstands, den es gewinnt. Diffusion ist daher über kurze Strecken schnell und über lange hoffnungslos."
- **Proposed:** „rund das $10^{\val{s122-o2-path-e}}$-Fache der Strecke, um die es tatsächlich vorankommt. Diffusion ist daher über kurze Strecken schnell und über lange aussichtslos."
- **Reason:** „einen Abstand gewinnen" is a calque of "the distance it gains"; „aussichtslos" is the usual word.

### L32
- **Where:** ch12_02.tex:267–269 (Example 12.2, statement)
- **Severity:** suggestion
- **Now:** „um einen \SI{\val{s122-ex-h}}{\nano\metre} breiten Spalt zu durchqueren, die Mitte des gemessenen Bereichs, sowie der Zeiten"
- **Proposed:** „um einen \SI{\val{s122-ex-h}}{\nano\metre} breiten Spalt (die Mitte des gemessenen Bereichs) zu durchqueren, sowie der Zeiten"
- **Reason:** After the infinitive the apposition no longer finds its noun.

### L33
- **Where:** ch12_02.tex:179–180
- **Severity:** suggestion
- **Now:** „Eine diffundierende Schicht wird manchmal als Front vorgestellt, die wie eine Welle vorrückt und jenseits derer nichts ist."
- **Proposed:** „Man stellt sich eine diffundierende Schicht manchmal als Front vor, die wie eine Welle vorrückt und jenseits derer nichts ist."
- **Reason:** The passive of „sich vorstellen" is stiff.

### L34
- **Where:** ch12_02.tex:222–223, 400; terms_new.md "walker"
- **Severity:** suggestion
- **Now:** „vieler unabhängiger Irrfahrer, die gemeinsam bei $x=0$ gestartet sind" / „für den Abstand zweier unabhängiger Irrfahrer"
- **Proposed:** „vieler unabhängig diffundierender Moleküle, die gemeinsam bei $x=0$ gestartet sind" / „für den Abstand zweier unabhängig diffundierender Moleküle"
- **Reason:** „Irrfahrer" was not found in German lecture notes (weak evidence); the plain wording says the same.

### L35
- **Where:** ch12_02.tex:473–474
- **Severity:** suggestion
- **Now:** „etwa um den Faktor \val{s122-ca-ratio} unter $k_\mathrm{d}$. Nur ein kleiner Teil der Enzymoberfläche, sein aktives Zentrum,"
- **Proposed:** „das etwa um den Faktor \val{s122-ca-ratio} unter $k_\mathrm{d}$ liegt. Nur ein kleiner Teil der Enzymoberfläche, das aktive Zentrum,"
- **Reason:** The trailing phrase has no verb; „sein" points into a compound.

### L36
- **Where:** ch12_02.tex:493–494
- **Severity:** suggestion
- **Now:** „Für eine Zelle von \SI{\val{s122-cell-um}}{\micro\metre} Breite, eine Größe, die wir als typisch wählen, braucht GFP"
- **Proposed:** „Für das Durchqueren einer Zelle von \SI{\val{s122-cell-um}}{\micro\metre} Breite, eine Größe, die wir als typisch wählen, braucht GFP"
- **Reason:** "to cross" is lost; GFP does not "need" a cell.

### L37
- **Where:** ch12_02_practice.tex:24 (Ü12, oxygen, b)
- **Severity:** suggestion
- **Now:** „als anschauliche Dauer eines Herzschlags."
- **Proposed:** „als Richtwert für die Dauer eines Herzschlags."
- **Reason:** A duration is not „anschaulich"; "illustrative" means a round example value.

### L38
- **Where:** ch12_02_solutions.tex:81
- **Severity:** suggestion
- **Now:** „aber keine Korrektur für Größe oder Ladung kommt auch nur annähernd an eine Lücke dieser Größe heran."
- **Proposed:** „aber keine Korrektur für Größe oder Ladung könnte eine Lücke dieser Größe auch nur annähernd schließen."
- **Reason:** Fidelity: the English says the correction cannot close the gap.

### L39
- **Where:** ch12_02_solutions.tex:123
- **Severity:** suggestion
- **Now:** „Bei $x=0$ ist die Exponentialfunktion gleich 1,"
- **Proposed:** „Bei $x=0$ hat die Exponentialfunktion den Wert 1,"
- **Reason:** A function is not a number (pilot L10).

### L40
- **Where:** ch12_02.tex:61–62; the same verb in ch12_02.tex:160–162 and ch12_02_solutions.tex:9–11, 129–130
- **Severity:** suggestion
- **Now:** „Wo sich das Profil nach oben biegt," / „wo es sich nach unten biegt,"
- **Proposed:** „Wo das Profil nach oben gekrümmt ist," / „wo es nach unten gekrümmt ist,"
- **Reason:** The Math note defines „Krümmung"; „gekrümmt" is the word German mathematics uses for a curve.

## Counts

| Severity | Count |
| --- | --- |
| error | 1 |
| should-fix | 14 |
| suggestion | 25 |
| **total** | **40** |

## The translator's notes (10), new terms (26) and titles

**Notes.** 1 flux: accept (`Stoffmengenstromdichte` is the term base's form for amounts; see "for OS" 4). 2 encounter:
accept, matches the `\term` in German 11.1. 3 encounter-limited reaction: accept (term base). 4 Spaltbreite: accept
(Wikipedia: „20–30 nm breite synaptische Spalt"). 5 stick/slip: not accepted as worded, see L14. 6 pair diameter:
accept, German 11.1 writes „Stoßdurchmesser des Paares". 7 symbols: accept; but see "for OS" 2 on the names of
x_rms and ⟨x²⟩. 8 impersonal example statements: accept (as the pilot). 9 law names: accept (Newtonsches
Reibungsgesetz is in teaching use; Wikipedia also has „Newtonsches Viskositätsgesetz"). 10 biology words: accept.

**New terms.** Accept 23 of 26 as proposed. Not as proposed: *stick, slip* (L14: Haftbedingung, Gleitbedingung),
*double-pane window* (L23: Zweischeiben-Isolierglas, Scheibenzwischenraum), *walker* (L34: no German source; reword).
Remark on *momentum flux*: Wikipedia writes „Impulsfluss", but the term base avoids „Fluss" for a flux density, so
„Impulsstromdichte" is consistent.

**Titles (stil_de.md §5a).** All 22 accepted: short noun phrases, written from the content, none a literal
rendering, no commercial wording noticed. Editor's choice only: four titles carry an article („Die kinetische
Deutung", „Ein glockenförmiges Profil", „Die Irrfahrt einzelner Moleküle", „Die Stokes-Einstein-Beziehung"), the
other eighteen do not.

## Verdict

The German of Chapter 12 carries the physics, signs and conditions of the English correctly and reads, for the most
part, like a German lecturer's text; the term base, §3b glosses, register and box names are followed, and the
structure matches the English item for item. The real defects are one wrong term (L1, „Volumenanteil" for a volume)
and a set of attachment and calque problems where a relative pronoun or a short phrase points the reader at the wrong
noun or the wrong direction (L2–L6, L9–L13). Once the error and the should-fix items are applied, the chapter is ready
for OS; the suggestions are polish.

## For OS (at most 5)

1. **stick / slip (L14).** „Form mit Haftbedingung / mit Gleitbedingung" is my proposal; „Haftbedingung" is attested,
   „Gleitbedingung" was not found (weak evidence). Alternative: keep the English once, „(engl. *stick*, *slip*)".
2. **Names of x_rms and ⟨x²⟩.** The text calls x_rms the „quadratisch gemittelte Verschiebung" (by analogy with the
   locked „quadratisch gemittelte Geschwindigkeit") and ⟨x²⟩ the „mittlere quadratische Verschiebung" (locked). The two
   names differ only in word order for two different quantities (a length and its square). Keep, or write x_rms as
   „Wurzel der mittleren quadratischen Verschiebung" at its first use.
3. **Irrfahrer (L34).** Keep the coined noun or reword.
4. **flux gloss.** `english_gloss_candidates.md` lists the 12.1 gloss under „Teilchenstromdichte", but 12.1 defines
   J_B in mol m⁻² s⁻¹ and so (correctly, by the term base's own parenthesis) uses „Stoffmengenstromdichte". Confirm.
5. **rate of encounters.** „Geschwindigkeit der Zusammentreffen" (note 2) is the literal analog of
   Reaktionsgeschwindigkeit; „Häufigkeit der Zusammentreffen" would read more naturally but loses the per-volume rate
   sense. I left it unflagged.

## English-source issues (for the English editor, not errors in the translation)

- ch12_01.tex:211 "falls with the collision cross-section" (falls as it grows) and ch12_01.tex:347 "the drag falls with
  the pressure" (falls together with it) use "falls with" in opposite senses (behind L6).
- ch12_01.tex:380 caption "the slope ½ of η∝T^{1/2}" can be read as "half of η" (behind L5).
