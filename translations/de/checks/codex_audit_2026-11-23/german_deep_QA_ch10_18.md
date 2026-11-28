# Adversarial QA of the Chapters 10–18 deep German audit

QA target: `review-workspace/german_deep_pass_ch10_18.md`  
Current German source: `translations\de`  
Consolidated-report exclusion reference: `review-workspace/OpenPChem_German_Language_Audit_for_Claude_2026-11-23.md`

## QA verdict

The original deep report was useful but materially overconfident about two constructions:

1. It treated every `mal` followed by a morphologically dative phrase as a case error. That is wrong where `gleich` or `von` legitimately governs the whole multiplication phrase, and also wrong at `src/ch13_02.tex:494–495`, where both factors are nominative. Only nine of the 17 `MLT` prose findings are genuine case mismatches.
2. It promoted several grammatical mathematical or technical idioms (`von einer Funktion gelöst`, finite `schießen über`, `nahe an das Gleichgewicht kommen`, `als … lesen`) to high-confidence defects. Those are dropped below.

After reopening every high-confidence item in current context and checking English where meaning mattered, the verified queue is:

- **29 high-confidence groups covering 31 concrete edit sites**;
- **13 medium-confidence groups covering 13 concrete edit sites**;
- **42 retained groups covering 44 concrete edit sites in total**.

The 29 high-confidence groups consist of 19 retained individual `H` groups, nine retained `MLT` groups, and original suggestion `S07`, which is upgraded. Two retained groups (`H18` and `H26`) each contain two occurrences.

No exact source location in the retained queue duplicates a finding in the consolidated report. The consolidated report does contain the same *type* of `aufspalten` defect in two string values, but the main-text locations retained here are separate current edit sites. All cited source line numbers remain correct. No textbook source was edited.

Decision meanings:

- **KEEP** — retain at the original confidence/severity, using the original replacement unless a correction is stated.
- **MODIFY** — retain with changed confidence, rationale, or replacement.
- **DROP** — remove from the actionable queue; the wording is acceptable or the proposed edit is too taste-based/risky.

## I. QA of the 29 individual high-confidence findings

| ID | Location | Decision | Adversarial finding | Final replacement, if retained |
|---|---|---|---|---|
| H01 | `src/ch10_01.tex:226` | **MODIFY → medium** | `auf einen Wert zufallen` is awkwardly close to English “falls toward”, but it is understandable and not an objective grammar error. Severity was inflated. | `der Druck sinkt von ... gegen ... statt gegen die ...` |
| H02 | `src/ch10_02_solutions.tex:47–48` | **MODIFY, retain high** | The line still needs an explicit relation between the unrounded and rounded values, but the earlier replacement unnecessarily erased why two figures are used. | `..., entsprechend den zwei signifikanten Stellen von $k$ also ...` |
| H03 | `src/ch10_02_solutions.tex:75` | **DROP** | `Weil $-1/x$ abgeleitet $1/x^2$ ergibt` is compact but established German classroom/math syntax. The longer nominalization is optional polishing, not a defect. | — |
| H04 | `src/ch10_03.tex:77–78` | **DROP** | `zu jedem $t$` can idiomatically mean “at every value/time (t)”. `für jedes $t$` is also good, but the current wording is not actionable under a conservative threshold. | — |
| H05 | `src/ch10_03.tex:317–318` | **DROP** | `Eine Gleichung wird von einer Funktion gelöst` is standard mathematical German. The marked word order does not make it erroneous. | — |
| H06 | `src/ch10_03.tex:507–508` | **DROP** | In technical German, finite `schießt/schießen über` is an accepted rendering of overshoot, and the following phrase supplies the exact curve as reference. The proposed expansion is optional. | — |
| H07 | `src/ch10_05.tex:58` | **DROP** | `etwas als X lesen` is idiomatic German for “interpret as X”; `es` can refer to the preceding reaction/equation as a whole. | — |
| H08 | `src/ch10_05.tex:435–436` | **DROP** | `eine Messung sieht` is a familiar technical metaphor. `erfasst` is more literal, but the current text is neither unclear nor unidiomatic enough to require editing. | — |
| H09 | `src/ch10_05.tex:446–447` | **MODIFY → medium** | The graph makes the metonymy recoverable, so this is not a high-confidence error. Still, a mechanism itself does not literally lie high on a graph, and naming its prediction is clearer. | `die vom Mechanismus vorhergesagte Kurve liegt im Übergangsbereich zu hoch` |
| H10 | `src/ch10_05_solutions.tex:71–72` | **KEEP high** | `$k$ wird ... auf zwei angegeben` omits `signifikante Stellen` and is not a complete standard construction. | `$k$ wird also mit zwei signifikanten Stellen angegeben` |
| H11 | `src/ch10_05_solutions.tex:117` | **KEEP high** | Standalone `einhalb` remains nonstandard/marked here; the mathematical value is best typeset directly. | `mit dem Faktor $1/2$` |
| H12 | `src/ch11_01.tex:132` | **KEEP high** | Even though the English also personifies the section, German `den Abschnitt ... gemessen hat` assigns the measurement to a section and is conspicuously unnatural. | `Der in Abschnitt~... gemessene steile Anstieg geht also auf den Anteil zurück.` |
| H13 | `src/ch11_01_practice.tex:4–6` | **KEEP high** | The steric factor is the quotient/result, not an agent that performs division. The German agentive construction is misleading. | `Ein sterischer Faktor ist der Quotient aus dem gemessenen präexponentiellen Faktor und dem von der Stoßtheorie vorhergesagten Wert ...` |
| H14 | `src/ch11_02.tex:213–214` | **DROP** | `nahe an das Gleichgewicht kommen` is a normal directional construction, parallel to `nahe an einen Rekord herankommen`. `dem Gleichgewicht nahekommen` is an alternative, not a correction. | — |
| H15 | `src/ch11_02.tex:497–499` | **MODIFY, retain high** | The attachment problem is real, but the previous replacement made EI itself the agent that “occupies enzyme molecules”, which is conceptually imprecise. | `Die Massenbilanz des Enzyms enthält jetzt einen zusätzlichen Term, EI. Dieser Term steht für Enzymmoleküle, die vom Inhibitor belegt sind, ohne zu reagieren – ähnlich wie ein Gas Oberflächenplätze belegt und sie dem Reaktanten entzieht.` |
| H16 | `src/ch11_02.tex:546–547` | **MODIFY → medium** | `pro Enzymmolekül des Enzyms` is redundant, not ungrammatical. The safer edit avoids introducing a more specific scientific label than necessary. | `die Geschwindigkeit pro Molekül des Enzyms aus \emph{E.~coli}` |
| H17 | `src/ch13_03.tex:244–246` | **KEEP high** | `der Fall von einem von ihnen` is a literal and non-native rendering of English “the drop from one of them”. `Übergang` is the normal event noun. | `jede Linie entsteht beim Übergang von einem dieser Niveaus auf dasselbe untere Niveau` |
| H18 | `src/ch15_02.tex:137–139` | **KEEP high** | Both subjects (`das Paar`, `jedes andere ... Paar`) undergo the split; standard intransitive `aufspalten` is reflexive. Two concrete sites. | Add `sich` in both clauses. |
| H19 | `src/ch15_02.tex:176` | **KEEP high** | Intransitive subject `seine entarteten Paare` requires reflexive `sich`. | `seine entarteten Paare spalten sich auf` |
| H20 | `src/ch15_02_solutions.tex:122` | **KEEP high** | Intransitive subject `Das Niveau` requires reflexive `sich`. | `Das Niveau spaltet sich in drei Niveaus auf` |
| H21 | `src/ch15_02.tex:192–194` | **KEEP high** | The supplement `nur wenige Nanometer groß` interrupts and fails to integrate cleanly into `so klein ..., dass`. The recast preserves the size relation. | `Ein Quantenpunkt ist ein Halbleiterkristall, der nur wenige Nanometer groß und damit so klein ist, dass ...` |
| H22 | `src/ch15_03.tex:390–391` | **MODIFY, retain high** | The mistranslation is real, but the previous replacement was syntactically heavy. English says the numerical inputs come through constants determined from spectra. | `Bei realen Molekülen stammen die benötigten Zahlenwerte aus den Schwingungskonstanten, die anhand ihrer Spektren bestimmt werden.` |
| H23 | `src/ch16_03.tex:387–388` | **KEEP high** | Singular count noun `Gas` needs an article in this context. | `selbst in einem Gas, das weit kälter ist als Raumtemperatur` |
| H24 | `src/ch17_03.tex:303–304` | **KEEP high** | Intransitive `das p-Niveau spaltet ... auf` requires `sich`. | `das p-Niveau spaltet sich somit in zwei Niveaus auf` |
| H25 | `src/ch17_03.tex:308` | **KEEP high** | Intransitive `ein s-Niveau spaltet ... auf` requires `sich`. | `ein s-Niveau spaltet sich nicht auf` |
| H26 | `src/ch17_03.tex:357–359` | **KEEP high** | Both intransitive occurrences require `sich`. Two concrete sites. | `warum sich 2p aufspaltet` and `das sich ... nicht aufspaltet` |
| H27 | `src/ch17_03.tex:383–384` | **KEEP high** | Intransitive `Das 3p-Niveau spaltet ... auf` requires `sich`. | `Das 3p-Niveau spaltet sich um ... auf` |
| H28 | `src/ch18_04.tex:182–183` | **MODIFY, retain high** | The missing reflexive is real. Adding the head noun `Term` makes the symbolic subject and word order unambiguous. | `Nach Gl.~... spaltet sich der Term ${}^{3}\mathrm{P}$ in die Niveaus ... auf` |
| H29 | `strings/ch18_02.py:81` | **KEEP high** | Here `zeigt` requires an accusative object: `die radiale Verteilung`; `dem Bohrschen Radius` is a genuine case mismatch, unlike several dropped `MLT` items. | `die radiale Verteilung multipliziert mit dem Bohrschen Radius` |

Result for this section: **19 groups remain high**, **3 move to medium**, and **7 are dropped**. (H02, H15, H22, and H28 also receive corrected replacements.)

## II. QA of the 17 `MLT` findings

The decisive test is not whether a dative-looking article follows `mal`, but what governs the entire phrase. `gleich` takes dative, and `von` can govern a complete product phrase. Formula symbols themselves do not show case. By contrast, predicate nominatives and accusative objects expose a real mismatch when the second factor alone appears in dative/genitive morphology.

| ID | Location | Decision | Adversarial finding | Final replacement, if retained |
|---|---|---|---|---|
| MLT01 | `src/ch10_02.tex:69` | **DROP** | `gleich` governs the product phrase; the formula is uninflected and `der Ableitung` legitimately marks dative. This is compact spoken formula syntax, not a case error. | — |
| MLT02 | `src/ch10_03.tex:68` | **KEEP high** | After copular `ist`, `dieselbe Exponentialfunktion` is nominative, whereas `einer Konstante` is dative/genitive. The factors are not parallel. | `dieselbe Exponentialfunktion, multipliziert mit einer Konstante` |
| MLT03 | `src/ch12_01.tex:114` | **DROP** | Both `einem Transportkoeffizienten` and `einem Gradienten` are dative under `gleich`; the original QA rationale was false. The phrasing is oral but grammatical. | — |
| MLT04 | `src/ch13_02.tex:494–495` | **DROP** | Both factors are nominative: `die Zahl` and `der Impuls`. The original report incorrectly called `der Impuls` dative. | — |
| MLT05 | `src/ch13_03_solutions.tex:93` | **DROP** | `gleich` governs the whole multiplication; the formula is uninflected and `der Ableitung` is legitimate dative. | — |
| MLT06 | `src/ch16_02.tex:39–40` | **KEEP high** | Predicate `die Masse` is nominative but `der Geschwindigkeit` is not; genuine mismatch. | `$p_x$ ist das Produkt aus der Masse und der Geschwindigkeit ...` |
| MLT07 | `src/ch16_02.tex:74` | **KEEP high** | Predicate begins in nominative (`die Länge`) and continues with `der Kraft`/`dem Sinus`; genuine mismatch. | `das Produkt aus der Länge des Griffs, dem Betrag der Kraft und dem Sinus des Winkels` |
| MLT08 | `src/ch16_02.tex:129–130` | **KEEP high** | Predicate `das Produkt ...` is nominative but the added factor is `dem Kreuzprodukt`; genuine mismatch. | `das Produkt zweier Komponenten, multipliziert mit dem Kreuzprodukt zweier Achsenpfeile` |
| MLT09 | `src/ch16_02.tex:184–185` | **KEEP high** | `einer Strecke` belongs to the genitive unit phrase, while `einem Impuls` switches to dative after `mal`. | `die [Einheit] des Produkts aus einer Strecke und einem Impuls` |
| MLT10 | `src/ch16_02.tex:311` | **KEEP high** | Subject starts nominative (`eine Koordinate`) and switches to `einer Ableitung`; genuine mismatch. | `das Produkt aus einer Koordinate und einer Ableitung nach einer Koordinate` |
| MLT11 | `src/ch16_02.tex:312` | **KEEP high** | Accusative object `die Einheit ...` is followed by `der Einheit`; genuine mismatch. | `Beide Seiten haben daher die Einheit $\mathrm{J^2\,s^2}$, multipliziert mit der Einheit von $f$.` |
| MLT12 | `src/ch16_02_solutions.tex:55` | **KEEP high** | Predicate begins nominative (`die Masse`) and switches to `der Geschwindigkeit`; genuine mismatch. | `Der Impuls ist das Produkt aus Masse und Geschwindigkeit` |
| MLT13 | `src/ch16_03.tex:176–178` | **KEEP high** | Predicate `eine Funktion` is nominative; `der normierten Ringfunktion` is not parallel. | `eine Funktion von $\theta$, multipliziert mit der normierten Ringfunktion ...` |
| MLT14 | `src/ch16_03_solutions.tex:19–20` | **DROP** | `von` can govern the entire integrand phrase; the formula is uninflected and `dem Flächenelement` marks dative. The proposed wording is possible but not necessary. | — |
| MLT15 | `src/ch17_01.tex:177` | **DROP** | Both nominal factors are dative under `gleich`: `der Exponentialfunktion` and `der Ableitung`. No case mismatch exists. | — |
| MLT16 | `src/ch18_01_practice.tex:51` | **DROP** | `gleich` governs the product; `$\Delta V$` is uninflected and `der Wahrscheinlichkeit` is legitimate dative. | — |
| MLT17 | `src/ch18_04_solutions.tex:100` | **DROP** | Same as MLT16: `$J$` is uninflected, and `einer Konstante` is dative under `gleich`. | — |

Result for this section: **9 high-confidence case errors retained; 8 false positives dropped**.

## III. QA of the medium-confidence list

Only the strongest fluency items survive. Items that merely substitute one acceptable mathematical idiom for another, or that risk changing a technical uncertainty concept, are dropped.

| ID | Location | Decision | Adversarial finding / final replacement |
|---|---|---|---|
| S01 | `src/ch10_01.tex:152` | **KEEP medium** | Scope is genuinely clearer as `multipliziert mit der (Gesamtordnung minus eins)-ten Potenz des Faktors`. The current spoken syntax remains understandable, hence medium only. |
| S02 | `src/ch10_01_solutions.tex:10–11` | **DROP** | `doppelt so viel` is normal German for a numerical amount/value; `so groß` is optional. |
| S03 | `src/ch10_02.tex:160–163` | **KEEP medium** | Retain `unter der Annahme, dass die Dosis bei $t=0$ sofort aufgenommen wird`; it removes a conspicuous `treated as` calque. |
| S04 | `src/ch10_02.tex:173–174` | **KEEP medium** | Retain `nimmt ... an, dass die Dosis bei $t=0$ sofort aufgenommen wird` for the same reason. |
| S05 | `src/ch10_02.tex:371–374` | **MODIFY, keep medium** | The awkward “passes through something” merits revision, but the replacement should stay close to the saturation logic: `Das geschieht, wenn nur eine begrenzte Zahl von Enzymmolekülen oder Plätzen auf einer Katalysatoroberfläche zur Verfügung steht und alle bereits belegt sind.` |
| S06 | `src/ch10_02.tex:414–418` | **DROP** | `den Langsamsten von ihnen` has a recoverable antecedent and is normal enough; the proposed repetition adds weight more than clarity. |
| S07 | `src/ch10_02_solutions.tex:131–132` | **MODIFY → high** | The rounded value is inserted with no verb/participle; this is the same structural defect as H02. Use: `... =\SI{...}{\per\hour}; auf die zwei signifikanten Stellen der gegebenen Geschwindigkeit gerundet ergibt das \SI{...}{\per\hour} (unten rechnen wir mit der dritten Stelle weiter) ...` |
| S08 | `src/ch10_03.tex:132–134` | **KEEP medium** | `nähert sich ... von unten/oben` is materially more native than the paired literal `steigt/fällt ... zu` while preserving the science. |
| S09 | `src/ch10_03.tex:205` | **DROP** | Replacing source `reliability` with `Unsicherheitsbereich` may alter the intended evaluation concept. The German is awkward, but this is not safe as a language-only edit without checking the data source. |
| S10 | `src/ch10_03.tex:269–270` | **KEEP medium** | Retain `Bei einem Temperatursprung wird die Lösung durch eine elektrische Entladung ... aufgeheizt`; it removes the delayed `diese` and ambiguous attachment without changing content. |
| S11 | `src/ch10_03.tex:376–377` | **KEEP medium** | `für aufeinanderfolgende irreversible Schritte erster Ordnung` is the clearer native ordering; current `in Folge` is understandable, so medium remains appropriate. |
| S12 | `src/ch10_03.tex:514–515` | **DROP** | `Werte ergeben sich zu ...` is established mathematical German. `betragen` is merely an alternative. |
| S13 | `src/ch10_05.tex:289–290` | **KEEP medium** | Retain `mit der (Gesamtordnung minus eins)-ten Potenz des Umrechnungsfaktors, hier der Potenz $\tfrac12$`; the explicit scope is worthwhile. |
| S14 | `src/ch10_05_solutions.tex:154–157` | **DROP** | Same risk as S09: `Zuverlässigkeit` may be inelegant, but changing it to an uncertainty limit can change the technical claim. |
| S15 | `src/ch11_01.tex:242–243` | **KEEP medium** | Retain `das Verhältnis des gemessenen präexponentiellen Faktors zu dem von der Stoßtheorie vorhergesagten`; it removes an asymmetrical ellipsis without changing the defined ratio. |
| S16 | `src/ch11_01.tex:569–571` | **DROP** | `Stufe` directly mirrors a discrete rounding increment and is comprehensible. `Rundungsschrittweite` is optional jargon, not a necessary improvement. |
| S17 | `src/ch11_02.tex:569–572` | **KEEP medium** | In the result/appositional reading, `nahe am Wert der DHPS` is cleaner than directional accusative `nahe an den Wert`. |
| S18 | `src/ch13_01.tex:31` | **DROP** | The relative pronoun `die` is correctly the object of `hält`; the momentary garden path is minor and resolves within the clause. |
| S19 | `src/ch14_04.tex:275–277` | **DROP** | `jedes für sich beantworten` is idiomatic distributive German. `jeweils einzeln` is not a necessary correction. |
| S20a | `src/ch10_01.tex:19` | **DROP** | `gleich welchen Stoff` is established, slightly elevated German for “regardless of which”; the longer paraphrase is optional. |
| S20b | `src/ch10_03.tex:354` | **DROP** | Same: `gleich welcher Schritt` is grammatical and clear. |
| S20c | `src/ch16_01.tex:473–474` | **DROP** | Same: `gleich welches $m_l$` is grammatical in context. |
| S20d | `src/ch16_02.tex:235` | **DROP** | Same: `gleich welcher Faktor` is grammatical in context. |
| S20e | `src/ch18_01.tex:12–13` | **DROP** | `gleich welcher Form` is grammatical; `unter $E_1$ herauskommen` is informal but clear and does not by itself justify the larger recast. |

Result for the original medium list: **S07 moves to high; 10 groups remain medium; 13 groups/sites are dropped**.

## IV. Verified final queue

### High confidence — 29 groups / 31 sites

- Individual IDs: `H02`, `H10`–`H13`, `H15`, `H17`–`H29` (19 groups; H18 and H26 each contain two sites).
- Case IDs: `MLT02`, `MLT06`–`MLT13` (9 groups/sites).
- Upgraded former suggestion: `S07` (1 group/site).

### Medium confidence — 13 groups / 13 sites

- Downgraded former high items: `H01`, `H09`, `H16`.
- Retained suggestions: `S01`, `S03`, `S04`, `S05`, `S08`, `S10`, `S11`, `S13`, `S15`, `S17`.

### Duplicate and safety checks

- Exact retained locations already in the consolidated report: **0**.
- Bad or stale retained line references: **0**.
- Retained replacements found to alter the intended science: **0** after correcting H15 and H22. S09 and S14 were dropped specifically because their proposed terminology could alter a technical claim.
- Files changed under `OpenPChemTextbook2026`: **0**.

## Completion metadata

- QA completion timestamp (local): **2026-11-23 21:28:29 -05:00**.
- Exact runtime/model identifier: **not exposed**.
- Reasoning-effort setting: **not exposed**.
- Token counts: **not exposed**.
- Elapsed runtime: **not exposed and not estimated**.
