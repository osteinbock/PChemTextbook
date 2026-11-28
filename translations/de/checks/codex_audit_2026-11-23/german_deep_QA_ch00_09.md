# Adversarial QA of the Chapters 00–09 deep German report

QA target: `review-workspace/german_deep_pass_ch00_09.md`  
Current German source: `translations\de`  
Deduplication references:

- `review-workspace/OpenPChem_German_Language_Audit_for_Claude_2026-11-23.md`
- `review-workspace/german_crossbook_microaudit.md`

## QA verdict

All 65 high-confidence groups and all 24 medium-confidence groups in the input report were reopened against the current German context. English was consulted where a replacement could change meaning. Exact line ranges were verified, and location ranges were compared for overlap—not merely identical starting lines—against both deduplication references.

The input report contains many useful new findings, but it overstates several defensible constructions: mathematical/scientific metaphors, compressed appositions, the project’s recurring concessive `gleich welcher/woher/aus welchem`, process-engineering `Strom`, and literal graph language. One item, H31, is an actual duplicate of consolidated finding T07-03.

Verified final queue:

- **25 high-confidence groups / 25 concrete sites**;
- **26 medium-confidence groups / 29 concrete sites**;
- **51 retained groups / 54 sites total**;
- **38 groups dropped** (including the one consolidated duplicate).

The three-site difference in the medium queue comes from H50 (two sites) and H64 (three sites). No retained replacement alters the intended science after the corrections recorded below. No textbook source file was edited.

Decision meanings:

- **KEEP** — retain at the input confidence with its proposed replacement.
- **MODIFY** — retain with changed confidence, narrower rationale, or a corrected safe replacement.
- **DROP** — remove as a duplicate, acceptable wording, taste-only change, or science-risky edit.

## I. QA of the 65 input high-confidence groups

### H01–H17

| ID | Location | Decision | QA reason / corrected replacement |
|---|---|---|---|
| H01 | `src/ch00_02.tex:438–440` | **MODIFY → medium** | The current scaling sentence is logically recoverable and grammatical, but the replacement states the area relation much more naturally. Retain as fluency, not error. Original replacement is safe. |
| H02 | `src/ch00_03.tex:23–25` | **MODIFY → medium** | `die Teilchen ... so wenige` is marked translationese, but changing the subject to concentration is a needless scientific reinterpretation. Safer replacement: `... und sie gelten, wenn es so wenige Teilchen des gelösten Stoffs gibt, dass sie sich selten begegnen.` |
| H03 | `src/ch00_03.tex:73–75` | **DROP** | `etwas mit einem Wert ansetzen` is idiomatic German; `den Teelöffel mit ... ansetzen` is not a wrong complement structure. The proposed recast is optional. |
| H04 | `src/ch00_03_solutions.tex:78–81` | **MODIFY → medium** | `wie der Caesars` is a recoverable elliptical genitive, though markedly stiff. `wie Caesars Atemzug` is a worthwhile fluency edit, not a high-confidence grammar error. |
| H05 | `src/ch01_01.tex:311–313` | **DROP** | `ein Gemisch gleicher Massen Helium und Argon` is compressed but possible scientific German. Adding `aus` is stylistic rather than necessary. |
| H06 | `src/ch01_02.tex:91–93` | **KEEP high** | After `hängt ... von zwei Größen ab`, the enumerated complements should remain dative. Current nominative `die Zahl ... und ihr ...` breaks case government. |
| H07 | `src/ch02_01.tex:60–62` | **KEEP high** | Even accepting the book’s concessive `gleich` style, `gleich aus welcher Übertragung` has the wrong semantic relation: energy is transferred *in a way*, not “from a transfer”. The proposed `unabhängig davon, auf welchem Weg ...` is safe. |
| H08 | `src/ch02_02.tex:119` | **MODIFY → medium** | `eng folgen` is understandable but a weak collocation here. `genauer folgt` is a clear improvement, but severity was inflated. |
| H09 | `src/ch02_02_solutions.tex:34–37` | **DROP** | The book systematically uses concessive `gleich wie groß` for “regardless how large”. It is marked but recoverable and cannot be singled out as a new objective error without revising the house pattern globally. |
| H10 | `src/ch02_04.tex:131–132` | **DROP** | Same defensible recurring house construction as H09. |
| H11 | `src/ch02_05.tex:412–415` | **DROP** | `es` can refer to the symbol/letter `μ` rather than the masculine expanded term `Koeffizient`. Changing it to `er` is optional and not an agreement error. |
| H12 | `src/ch03_01.tex:235–238` | **KEEP high** | `Pro Mol gebildetes Wasser` cannot serve as the subject of `lautet die Verbrennung`. The finite conditional recast is necessary and safe. |
| H13 | `src/ch03_02.tex:133–137` | **KEEP high** | `für alle Spezies derselben` has no well-formed attachment. The proposed finite relative clause restores it without changing content. |
| H14 | `src/ch03_02_solutions.tex:100–102` | **MODIFY, retain high** | `dasselbe eine CO2` is genuinely malformed, but the input replacement leaves the basis of “pro Mol” implicit. Use: `Das Kohlenstoffatom des Methanols ist bereits an Sauerstoff gebunden; pro Mol Brennstoff bildet seine Verbrennung daher ebenso ein Mol CO2 wie die des Methans, setzt aber weniger Energie frei.` |
| H15 | `src/ch03_03.tex:48–51` | **DROP** | In electrical prose a heater/conductor can `einen Strom führen`. `Durch ... fließt` is smoother but not a necessary correction. |
| H16 | `src/ch03_03_practice.tex:9–11` | **DROP** | Same acceptable electrical collocation as H15. |
| H17 | `src/ch03_03_solutions.tex:128–130` | **KEEP high** | `bis auf ... gleich dem tabellierten Wert` lacks the idiomatic comparison relation. `stimmt bis auf ... mit ... überein` is required. |

### H18–H35

| ID | Location | Decision | QA reason / corrected replacement |
|---|---|---|---|
| H18 | `src/ch04_01.tex:100–102` | **DROP** | `Bei N Molekülen, jedes in einer von zwei Hälften` is a permissible compressed apposition in a counting explanation. Adding `befinden können` is optional expansion. |
| H19 | `src/ch04_01.tex:316–318` | **MODIFY, retain high** | The absolute phrase `die aufgeräumt aussehenden eingeschlossen` is valid; replacing it with `einschließlich` is taste-only. The objective issue is orthography in the equality comparison: use `genauso wahrscheinlich wie`, one word. |
| H20 | `src/ch04_02_solutions.tex:51–53` | **DROP** | Concessive `gleich woher` is an established, if elevated, construction and part of the same house pattern as `gleich welcher`. |
| H21 | `src/ch04_03.tex:16–17` | **MODIFY, retain high** | The current object structure is malformed. A safer, less ambiguous recast than either input alternative is: `Auf eine rückwärts betriebene Maschine angewandt, setzt dieselbe Überlegung auch Kältemaschinen und Wärmepumpen eine Grenze.` |
| H22 | `src/ch04_03.tex:252` | **DROP** | `gleich welchen Weg er nimmt` is grammatical elevated German; the longer paraphrase is optional. |
| H23 | `src/ch04_03.tex:397–399` | **MODIFY → medium** | The quotient apposition is recoverable, but `Arbeit, die wir bezahlen` is a weak calque. The input replacement with `anhand ... Verhältnis ... Arbeit, die wir aufwenden` is a strong fluency edit. |
| H24 | `src/ch04_04.tex:49–52` | **MODIFY → medium** | `Jeder Stoff, Element oder Verbindung` is understandable as a compressed classification but conspicuously English-shaped. `ob Element oder Verbindung` is worthwhile, not an objective error. |
| H25 | `src/ch04_04.tex:443–446` | **DROP** | The absolute phrase `jeder Stoff rein ... gewichtet ...` is compressed scientific prose but remains parseable; the proposed full clause is disproportionately heavy. |
| H26 | `src/ch04_04.tex:523–526` | **DROP** | Both `Gegenstück jenes Gesetzes` and `Gegenstück zu jenem Gesetz` are grammatical. This is preference only. |
| H27 | `src/ch05_01.tex:379–381` | **DROP** | `jedes` has the immediately recoverable plural antecedent `Elemente`; repeating `Element` is optional clarification. |
| H28 | `src/ch05_04.tex:345–347` | **KEEP high** | `das setzt sein chemisches Potential ... unter das ...` is an English-shaped and incomplete German result construction. `dadurch liegt ... unter dem ...` is safe. |
| H29 | `src/ch06_04.tex:127–128` | **MODIFY → medium** | `zur Luft innen/außen` is grammatical enough but abrupt. The parallel `zur Luft im Inneren / zur Außenluft` is a clear fluency improvement. |
| H30 | `src/ch06_01_practice.tex:54–57` | **MODIFY → medium** | The nominalized indirect question is technically grammatical but hard to parse. `um welchen Faktor ... übersteigt` is better task language, not an error correction. |
| H31 | `src/ch07_02.tex:156–158` | **DROP — duplicate** | This overlaps consolidated finding T07-03 at `src/ch07_02.tex:157–158`, which already replaces `gleich mit welcher Maschine`. It is not a new finding. |
| H32 | `src/ch07_02.tex:160–162` | **MODIFY → medium** | In process engineering `Strom` can mean a material stream; it is not simply wrong. `reinen Stoffstrom` is nevertheless clearer for general readers. |
| H33 | `src/ch07_03.tex:11–13` | **MODIFY → medium** | The sharing metaphor is recoverable but awkward because the solvent is also the liquid. The proposed joint-location recast is safe fluency work. |
| H34 | `src/ch07_03.tex:29–31` | **DROP** | Variables and sums can idiomatically `zählen` terms/particles in mathematical explanation. `berücksichtigt` is optional. |
| H35 | `src/ch07_03.tex:32–33` | **DROP** | `gleich welcher Art sie sind` is grammatical concessive German and a deliberate recurring house construction. |

### H36–H52

| ID | Location | Decision | QA reason / corrected replacement |
|---|---|---|---|
| H36 | `src/ch07_03.tex:73–77` | **KEEP high** | The paired predicate begins with nominative (`der Siedepunkt`) but continues with dative ellipses after `minus` (`dem`). The `Differenz zwischen ... und ...` recast fixes real case/attachment trouble. |
| H37 | `src/ch07_03.tex:256–259` | **DROP** | `gleich aus welchen Ionen` is a valid concessive construction in the project’s established style. |
| H38 | `src/ch07_03.tex:305–310` | **KEEP high** | Nearest-antecedent `darunter` can incorrectly make the sucrose value relative to the glucose value. Naming the common baseline (`Gefrierpunkt reinen Wassers`) prevents a language-created factual misreading. |
| H39 | `src/ch07_03.tex:399–403` | **MODIFY → medium** | The pronouns are recoverable and the sentence is grammatical, but `einer Lösung Druck geben` is poor collocation. Retain the proposed `in ihr ... erzeugen wie im Zellinneren` as fluency, not high-confidence error. |
| H40 | `src/ch07_03.tex:472–476` | **DROP** | `in nahezu ihren Konzentrationen im Blut` has a clear possessive antecedent and is grammatical. `denselben ... wie` is merely more explicit. |
| H41 | `src/ch07_03.tex:480–482` | **KEEP high** | A pressure *difference* cannot itself be “higher on the blood side”. The sentence conflates pressure and transmembrane pressure difference; the two-sentence replacement is necessary and scientifically safe. |
| H42 | `src/ch07_04.tex:56–58` | **DROP** | `ein Dampf von nahezu der Zusammensetzung ...` is idiomatic German. `mit derselben ... wie` is an alternative only. |
| H43 | `src/ch07_04.tex:193–196` | **DROP** | A boiling liquid can causatively `Dampf aufsteigen lassen`; the current wording is neither unclear nor ungrammatical. |
| H44 | `src/ch07_04.tex:208–211` | **MODIFY → medium** | `jede Stufe weniger gewinnt` is understandable from the graph context but has an unexpressed object. `eine geringere Anreicherung bewirkt` is a strong fluency edit. |
| H45 | `src/ch07_04.tex:342–345` | **DROP** | `von einem Referenzwert aus gemessen` is a valid German reference construction. `relativ zu` is shorter but optional. |
| H46 | `src/ch07_05.tex:68–71` | **KEEP high** | Current word order makes `γ` look like the reported value rather than the quantity whose value is reported. `weist für γ ... einen Wert von etwa ... auf` safely restores the relation. |
| H47 | `src/ch07_05.tex:89–93` | **MODIFY → medium** | `sich die Flüssigkeit teilen` is grammatical but reverses the natural perspective and reads awkwardly. The joint-location replacement is a worthwhile fluency edit. |
| H48 | `src/ch07_05.tex:100–104` | **KEEP high** | The passive makes `Luft` the apparent measuring agent. `Man bestimmt sie anhand der relativen Luftfeuchte ...` fixes a real attachment error. |
| H49 | `src/ch07_05.tex:225–229` | **DROP** | `gleich aus welchem Salz es stammt` is grammatical concessive German and matches the established house pattern. |
| H50 | `src/ch07_05.tex:329–331,345–346` | **MODIFY → medium** | For plotted measurements, `von den Geraden abweichen` is more native than `von den Geraden abbiegen`, but the graphic metaphor remains understandable. Retain both sites as medium, not high. |
| H51 | `src/ch07_05.tex:355–360` | **DROP** | `A und B entfernen ... beide` is grammatically valid; late `beide` is an emphasis choice. The correlative rewrite is preference only. |
| H52 | `src/ch07_05.tex:369–371` | **DROP** | German mathematical usage permits `10 mit dem Ergebnis potenzieren` for raising 10 to that exponent. `die Zehnerpotenz bilden` is optional. |

### H53–H65

| ID | Location | Decision | QA reason / corrected replacement |
|---|---|---|---|
| H53 | `src/ch08_01_solutions.tex:69–72` | **KEEP high** | `was ... übereinstimmt` lacks the object/comparison complement. The semicolon plus `stimmt ... mit ... überein` is required. |
| H54 | `src/ch08_02.tex:396–397` | **MODIFY → medium** | Points can be visualized as bending, so this is not an objective error; `weichen ... von der Geraden ab` is nevertheless the more native description. |
| H55 | `src/ch08_04.tex:9–12` | **KEEP high** | `und für die realen Gase zu etwas mehr` has no recoverable finite predicate in the coordinated structure. The proposed full clause preserves meaning. |
| H56 | `src/ch08_04.tex:366–368` | **KEEP high** | `außerhalb davon konvergieren` lacks a properly named solution/result, and `ihr Ergebnis zählt` is a calque. The proposed replacement fixes both without changing the numerical method. |
| H57 | `src/ch09_01.tex:16–20` | **KEEP high** | The infinitive `ein Kabel ... zu verlegen` currently attaches to `gesendet wurden`. `bei den Versuchen zur Verlegung ...` restores the intended event. |
| H58 | `src/ch09_01.tex:294–299` | **KEEP high** | As in H17/H53, `bis auf ... gleich der ...` is malformed comparison syntax. The complete `stimmt ... mit ... überein` sentence is safe. |
| H59 | `src/ch09_03.tex:200–204` | **MODIFY, retain high** | The input’s compound `Nennleistungsspannung` is unestablished and unnecessary. The same section already uses `Spannung bei Nennleistung`. Use: `Arbeitet jede Zelle bei Nennleistung mit einer Spannung von ...` |
| H60 | `src/ch09_03.tex:380–386` | **KEEP high** | `die Arbeit, die Ladung ... zu tragen` lacks a grammatical controller and uses the wrong motion collocation. `die erforderlich ist, um die Ladung ... zu bewegen` is safe. |
| H61 | `strings/ch05_04.py:66–68` | **MODIFY, retain high** | `fällt sie weiter langsam` has objectively wrong/marked adverb order. Preserve the reference curve explicitly: `bei Stickstoff fällt sie langsam weiter, während die Messwerte nach oben von ihr abweichen`. |
| H62 | `strings/ch06_03.py:38–41` | **KEEP high** | `bis auf #16 Prozent bei null` does not express a bounded deviation. `Der Betrag der Abweichung bleibt bei höchstens #16 Prozent ...` is accurate. |
| H63 | `strings/ch07_03.py:54` | **MODIFY → medium** | The curve metaphor is understandable; `weichen ... nach oben von ihr ab` is more native but not a high-confidence error. |
| H64 | `strings/ch07_05.py:71,86` | **MODIFY → medium** | Three concrete `biegen ... über/ab` occurrences describe plotted values/curves. The proposed `weichen ... nach oben von ... ab` forms are better German, but the originals remain recoverable. |
| H65 | `strings/ch09_02.py:61–63` | **KEEP high** | `bis auf etwa ein Millivolt beieinander` does not cleanly state maximum separation. `höchstens etwa ein Millivolt auseinander` is exact and safe. |

Result for the input high list: **24 remain high, 17 move to medium, and 24 are dropped**. H31 is the sole exact/overlapping duplicate.

## II. QA of the 24 input medium-confidence groups

Only the strongest fluency items survive; M07 is upgraded because it repeats a structurally malformed comparison already confirmed at three high-confidence sites.

| ID | Location | Decision | QA reason / corrected replacement |
|---|---|---|---|
| M01 | `src/ch00_02.tex:345–348` | **DROP** | “The way through which time enters a function” is a common mathematical metaphor and remains clear. |
| M02 | `src/ch00_02.tex:554–557` | **MODIFY, keep medium** | Retain, but use the cleaner safe wording: `Jede Halbwertszeit entspricht im Diagramm derselben waagerechten Strecke und einem Abfall um $\log_{10}2=...$ Größenordnungen.` |
| M03 | `src/ch00_03.tex:134–140` | **KEEP medium** | `liegt um den Faktor ... von jeder Schranke entfernt` is a conspicuous English-shaped multiplicative-distance phrase; `unterscheidet sich ... um denselben Faktor` is safer. |
| M04 | `src/ch00_03_solutions.tex:90–94` | **DROP** | `einen Atemzug nehmen` is established German. |
| M05 | `src/ch03_02.tex:41–44` | **MODIFY, keep medium** | The metaphor `hinter beiden Seiten` is odd but recoverable. Minimal replacement: `... stehen auf beiden Seiten jeder ausgeglichenen Gleichung dieselben Elemente ...` |
| M06 | `src/ch03_02.tex:357–360` | **DROP** | `behält ... für die Doppelbindung` is a normal bookkeeping metaphor in this derivation. |
| M07 | `src/ch03_02.tex:436–439` | **MODIFY → high** | `bis auf ... gleich dem Wert` is the same malformed comparison as H17, H53, and H58. Use: `Mit der Kondensation ergeben sich ...; dieser Wert stimmt bis auf ... (also ... %) mit dem Tabellenwert überein.` |
| M08 | `src/ch03_02_practice.tex:36–42` | **DROP** | `Wievielmal so viel ... wie` is dense but grammatical. `um welchen Faktor mehr` can ambiguously change the requested ratio into an excess factor. |
| M09 | `src/ch03_03_solutions.tex:83–86` | **KEEP medium** | `ändern sich fast gleich mit der Temperatur` is a weak calque; `in ähnlicher Weise` is a safe fluency improvement. |
| M10 | `src/ch04_03.tex:142–145` | **KEEP medium** | `Wärme über den endlichen Unterschied abgeben` is an English-shaped relation. `bei dem endlichen Temperaturunterschied` is native and exact. |
| M11 | `src/ch04_03.tex:371–376` | **DROP** | Copular plural is valid in `Der Preis ... sind die Prozentpunkte`; the causal metaphor is clear. |
| M12 | `src/ch04_04.tex:361–363` | **DROP** | `Messungen ... durch Clayton und Giauque` is standard German nominal style; attachment is not genuinely ambiguous in context. |
| M13 | `src/ch05_04.tex:215–220` | **DROP** | Mathematical areas/contributions can idiomatically `positiv/negativ zählen`. |
| M14 | `src/ch06_01.tex:120–123` | **DROP** | `unter einem Druck von ...` is standard German for “under/at a pressure of”, not necessarily “below”. |
| M15 | `src/ch06_04.tex:229–232` | **DROP** | `groß gegen` is established mathematical/physical comparison language. |
| M16 | `src/ch07_02.tex:204–208` | **KEEP medium** | `Anteil der Moleküle ..., die A sind` is grammatical but English-shaped; `Anteil der A-Moleküle` is materially cleaner. |
| M17 | `src/ch07_02.tex:376–379` | **KEEP medium** | A tabulated value “counting” molecules is recoverable but marked; `berücksichtigt` states inclusion more naturally. |
| M18 | `src/ch08_01.tex:120–121` | **DROP** | `im Gemisch bei dessen momentaner Zusammensetzung` has a clear possessive antecedent and is ordinary technical prose. |
| M19 | `src/ch08_01.tex:505–508` | **DROP** | In a definitional identity, `Die Konstanten ... sind dieses K unter zwei Näherungen` is compact but intelligible; `entsprechen` is preference. |
| M20 | `src/ch09_02.tex:272–276` | **DROP** | `in beide Richtungen zur Reaktion bringen` is understandable. The proposed addition `je nach Konzentration` expands the claim unnecessarily. |
| M21 | `src/ch09_03.tex:411–414` | **DROP** | `Jedes Ion zählt` is a familiar contribution metaphor, reinforced by `Gewicht` in the next clause. |
| M22 | `strings/ch04_02.py:63–64` | **KEEP medium** | `Säuren und leichte darunter` can momentarily make `leichte` modify `Säuren`. Repeating `Flüssigkeiten` safely removes the ambiguity. |
| M23 | `strings/ch04_03.py:36–40` | **DROP** | Thermodynamic quantities of heat can be contrasted as `die beiden Wärmen`; `Wärmemengen` is optional terminology polishing. |
| M24 | `strings/ch09_03.py:48–49` | **KEEP medium** | `Wert des Kaliumions` leaves the plotted quantity implicit. `Gleichgewichtspotential` is established by the surrounding section and safely names it. |

Result for the input medium list: **M07 moves to high, 9 remain medium, and 14 are dropped**.

## III. Verified final queue

### High confidence — 25 groups / 25 sites

`H06`, `H07`, `H12`–`H14`, `H17`, `H19`, `H21`, `H28`, `H36`, `H38`, `H41`, `H46`, `H48`, `H53`, `H55`–`H62`, `H65`, and upgraded `M07`.

### Medium confidence — 26 groups / 29 sites

- Downgraded input-high groups: `H01`, `H02`, `H04`, `H08`, `H23`, `H24`, `H29`, `H30`, `H32`, `H33`, `H39`, `H44`, `H47`, `H50`, `H54`, `H63`, `H64`.
- Retained input-medium groups: `M02`, `M03`, `M05`, `M09`, `M10`, `M16`, `M17`, `M22`, `M24`.
- H50 covers two sites; H64 covers three sites. All other medium groups cover one site each.

### Deduplication and safety checks

- Overlapping retained locations already in the consolidated report: **0**.
- Dropped duplicate: **H31**, overlapping consolidated T07-03 at `src/ch07_02.tex:157–158`.
- Overlapping retained locations already in `german_crossbook_microaudit.md`: **0**.
- Stale or incorrect retained line ranges: **0**.
- Retained replacements found to alter the intended science: **0**, after correcting H02, H14, H21, H59, H61, M02, M05, and M07.
- Source files changed: **0**.

## IV. Recurring false-positive patterns discovered by QA

1. **Concessive `gleich`.** The book repeatedly and deliberately uses `gleich wie groß`, `gleich welcher`, `gleich woher`, and `gleich aus welchem` in the sense “regardless of”. These may be elevated or less common than `unabhängig davon`, but they are not automatically errors. H09, H10, H20, H22, H35, H37, and H49 were therefore dropped; H31 was dropped as a consolidated duplicate. H07 remains because `aus welcher Übertragung` has a separate semantic/collocational defect.
2. **Technical metaphors.** Functions can “take in” variables, areas can count positive/negative, variables can count terms, conductors can carry current, and plotted points can visually bend. Only the strongest non-native cases remain, usually at medium confidence.
3. **Compressed scientific apposition.** Several input findings expanded grammatical appositions into long finite clauses. H03, H18, H25, and H27 were dropped where the compression remained clear.
4. **Science-risky precision edits.** Proposed terminology was rejected or narrowed where it could change meaning: concentration in H02, `Nennleistungsspannung` in H59, the ratio wording in M08, and added concentration causality in M20.

## Completion metadata

- Completion timestamp (local): **2026-11-23 21:48:21 -05:00**.
- Exact runtime/model identifier: **not exposed**.
- Reasoning-effort setting: **not exposed**.
- Token counts: **not exposed**.
- Elapsed runtime: **not exposed and not estimated**.
