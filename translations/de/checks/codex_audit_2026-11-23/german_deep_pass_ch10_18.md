# Deep second-pass German audit: Chapters 10–18

Prepared: 2026-11-23  
Audited source root: `translations\de`  
Matching English root consulted where needed: `book\src`

## Executive summary

This is a paragraph-level second pass over the **current** German source, after the 2026-11-22 correction pass. Every item already present in `OpenPChem_German_Language_Audit_for_Claude_2026-11-23.md` was excluded. The findings below are therefore **new findings only**.

- **46 high-confidence finding groups**, covering **48 concrete occurrences**. Seventeen of the groups are instances of one recurring case/coordination defect (`mal` followed by a dative phrase); six further groups contain intransitive `aufspalten` without `sich`.
- **20 medium-confidence suggestion groups**, covering **24 concrete occurrences**. These are kept separate and should not be treated as objective errors.
- One of the high-confidence findings is in a rendered German string value. English keys, identifiers, comments, and extraction scaffolds were ignored.
- No science review was performed. English was checked only to establish intended meaning or a clear calque.
- No file under `OpenPChemTextbook2026` was changed.

## Scope and coverage

All **102** matching TeX files were reread: every opener, main section, practice file, and solution file from Chapter 10 through Chapter 18. All **31** corresponding German string modules were also checked, considering only user-visible German values.

| Chapter | TeX files | String modules |
|---|---:|---:|
| 10 | 16 | 5 |
| 11 | 10 | 3 |
| 12 | 7 | 2 |
| 13 | 13 | 4 |
| 14 | 13 | 4 |
| 15 | 10 | 3 |
| 16 | 10 | 3 |
| 17 | 10 | 3 |
| 18 | 13 | 4 |

Line numbers and quoted wording were rechecked against the current files. Deliberate or defensible choices were left alone, including the locked terminology (`freie Enthalpie`, `Reaktanten`, `Stoffmengenanteil`, `Geschwindigkeitskonstante`, `Realgasfaktor`, `Arrhenius-Diagramm`), intentional `vier Mal`, equation-continuation punctuation, and the normal sentence in `src/ch17_01.tex:235–240` ending in `ist eine Wellenzahl`. Transitive uses such as `Die Kopplung spaltet das Niveau auf` are also correct; only genuinely intransitive uses are flagged below.

## I. High-confidence new findings

### A. Individual errors and should-fix items

| ID | Severity | Current location and wording | Proposed replacement | Rationale | Confidence |
|---|---|---|---|---|---|
| H01 | should-fix | `src/ch10_01.tex:226` — `der Druck fällt von ... auf ... zu statt auf die ...` | `der Druck sinkt von ... gegen ... statt gegen die ...` | `auf einen Wert zufallen` is an English-shaped collocation here; German mathematical prose uses `gegen einen Wert sinken` or `sich einem Wert nähern`. | high |
| H02 | error | `src/ch10_02_solutions.tex:47–48` — `auf die zwei signifikanten Stellen von $k$ also ...` | `auf zwei signifikante Stellen gerundet also ...` | The current adverbial phrase lacks the participle that states what is being done and attaches `von $k$` awkwardly. | high |
| H03 | should-fix | `src/ch10_02_solutions.tex:75` — `Weil $-1/x$ abgeleitet $1/x^2$ ergibt` | `Weil die Ableitung von $-1/x$ gleich $1/x^2$ ist` | The current participial construction is compressed translationese rather than normal mathematical German. | high |
| H04 | error | `src/ch10_03.tex:77–78` — `die Gleichung gilt also genau dann zu jedem $t$, wenn ...` | `die Gleichung gilt also genau dann für jedes $t$, wenn ...` | A proposition holds **für** jedes (t), not `zu jedem $t$`. | high |
| H05 | should-fix | `src/ch10_03.tex:317–318` — `Ohne ihre rechte Seite beschriebe diese Gleichung den Zerfall von B allein; gelöst würde sie von der einzelnen Exponentialfunktion ...` | `Ohne die rechte Seite beschriebe diese Gleichung den Zerfall von B allein; ihre Lösung wäre die einzelne Exponentialfunktion ...` | `gelöst würde sie von` is an overly literal passive and gives the mathematical function an unnatural agent role. | high |
| H06 | error | `src/ch10_03.tex:507–508` — `die Euler-Werte schießen über und pendeln von einer Seite der exakten Kurve zur anderen` | `die Euler-Werte schießen über die exakte Kurve hinaus und pendeln von einer Seite der Kurve zur anderen` | German `überschießen`/`über … hinausschießen` needs the reference point; bare `schießen über` is incomplete here. | high |
| H07 | should-fix | `src/ch10_05.tex:58` — `Man könnte es als einen einzigen trimolekularen Schritt lesen.` | `Man könnte die Gesamtreaktion als einen einzigen trimolekularen Schritt deuten.` | `es … lesen` is a literal rendering of “read it as”; naming the antecedent and using `deuten` is idiomatic. | high |
| H08 | should-fix | `src/ch10_05.tex:435–436` — `den eine Messung sieht` | `den eine Messung erfasst` | Measurements do not normally `sehen` a reaction step in German technical prose. English source: “which a measurement sees”. | high |
| H09 | should-fix | `src/ch10_05.tex:446–447` — `der Mechanismus liegt im Übergangsbereich zu hoch` | `die vom Mechanismus vorhergesagte Kurve liegt im Übergangsbereich zu hoch` | A mechanism itself cannot occupy a high position in a graph; the current sentence preserves the English ellipsis too literally. | high |
| H10 | error | `src/ch10_05_solutions.tex:71–72` — `$k$ wird also auf zwei angegeben` | `$k$ wird also mit zwei signifikanten Stellen angegeben` | `auf zwei` is missing the quantity being counted. | high |
| H11 | error | `src/ch10_05_solutions.tex:117` — `mit dem Faktor einhalb` | `mit dem Faktor $1/2$` | `einhalb` is not the standard standalone spelling here; mathematical notation is unambiguous and consistent. | high |
| H12 | should-fix | `src/ch11_01.tex:132` — `Der steile Anstieg, den Abschnitt~... gemessen hat` | `Der in Abschnitt~... gemessene steile Anstieg` | A section does not perform a measurement; the current relative clause is an English calque with the wrong semantic agent. | high |
| H13 | should-fix | `src/ch11_01_practice.tex:4–6` — `Ein sterischer Faktor teilt den gemessenen präexponentiellen Faktor durch den Wert der Stoßtheorie` | `Ein sterischer Faktor ist der Quotient aus dem gemessenen präexponentiellen Faktor und dem von der Stoßtheorie vorhergesagten Wert` | The factor is the result of the division, not an agent that performs it. | high |
| H14 | should-fix | `src/ch11_02.tex:213–214` — `nahe an das Gleichgewicht kommt` | `dem Gleichgewicht nahekommt` | This is the established German collocation; the current phrase is a literal “comes close to equilibrium”. | high |
| H15 | error | `src/ch11_02.tex:497–499` — `Die Massenbilanz des Enzyms hat jetzt einen Term mehr, EI, ähnlich wie ein Gas, das Oberflächenplätze besetzt, ohne zu reagieren, sie dem Reaktanten wegnimmt.` | `Die Massenbilanz des Enzyms enthält jetzt einen zusätzlichen Term, EI. EI belegt Enzymmoleküle, ohne zu reagieren, ähnlich wie ein Gas Oberflächenplätze belegt und sie dem Reaktanten entzieht.` | In the current sentence, `ähnlich wie` can attach to the term or the balance, while `sie` is stranded after the relative clause. The recast restores a clear subject and antecedent. | high |
| H16 | should-fix | `src/ch11_02.tex:546–547` — `die Geschwindigkeit pro Enzymmolekül des Enzyms aus \emph{E.~coli}` | `die Geschwindigkeit pro Molekül der DHPS aus \emph{E.~coli}` | `pro Enzymmolekül des Enzyms` is tautological and cumbersome. | high |
| H17 | should-fix | `src/ch13_03.tex:244–246` — `jede Linie ist der Fall von einem von ihnen auf dasselbe untere Niveau` | `jede Linie entsteht beim Übergang von einem dieser Niveaus auf dasselbe untere Niveau` | `Fall` is a false-friend-like literalization of English “each line is a fall from one of them”; `Übergang` is the idiomatic German event noun. | high |
| H18 | error | `src/ch15_02.tex:137–139` — `das Paar spaltet in ... auf` and `Jedes andere entartete Paar ... spaltet ... auf` | `das Paar spaltet sich in ... auf` and `Jedes andere entartete Paar ... spaltet sich ... auf` | Intransitive `aufspalten` is reflexive in standard German. | high |
| H19 | error | `src/ch15_02.tex:176` — `seine entarteten Paare spalten auf` | `seine entarteten Paare spalten sich auf` | Missing reflexive pronoun in an intransitive use. | high |
| H20 | error | `src/ch15_02_solutions.tex:122` — `Das Niveau spaltet in drei Niveaus auf` | `Das Niveau spaltet sich in drei Niveaus auf` | Missing reflexive pronoun in an intransitive use. | high |
| H21 | error | `src/ch15_02.tex:192–194` — `Ein Quantenpunkt ist ein Halbleiterkristall, der so klein ist, nur wenige Nanometer groß, dass ...` | `Ein Quantenpunkt ist ein Halbleiterkristall, der nur wenige Nanometer groß und damit so klein ist, dass ...` | The parenthetic adjective phrase interrupts the correlative construction `so …, dass` and leaves `groß` without a clean syntactic attachment. | high |
| H22 | error | `src/ch15_03.tex:390–391` — `Reale Moleküle liefern die Zahlen über die Schwingungskonstanten, die aus ihren Spektren bestimmt werden.` | `Die benötigten Zahlenwerte liefern bei realen Molekülen die aus ihren Spektren bestimmten Schwingungskonstanten.` | The current German says “numbers about the vibrational constants”. The English means that the constants supply the numerical data: “Real molecules supply the numbers through the vibrational constants measured from their spectra.” | high |
| H23 | error | `src/ch16_03.tex:387–388` — `selbst in Gas, das weit kälter ist als Raumtemperatur` | `selbst in einem Gas, das weit kälter ist als Raumtemperatur` | Singular count noun `Gas` requires an article here. | high |
| H24 | error | `src/ch17_03.tex:303–304` — `das p-Niveau spaltet somit in zwei Niveaus auf` | `das p-Niveau spaltet sich somit in zwei Niveaus auf` | Missing reflexive pronoun in an intransitive use. | high |
| H25 | error | `src/ch17_03.tex:308` — `ein s-Niveau spaltet nicht auf` | `ein s-Niveau spaltet sich nicht auf` | Missing reflexive pronoun in an intransitive use. | high |
| H26 | error | `src/ch17_03.tex:357–359` — `warum 2p aufspaltet` and `Das 2s-Niveau, das ... nicht aufspaltet` | `warum sich 2p aufspaltet` and `Das 2s-Niveau, das sich ... nicht aufspaltet` | Both intransitive uses need `sich`. | high |
| H27 | error | `src/ch17_03.tex:383–384` — `Das 3p-Niveau spaltet um ... auf` | `Das 3p-Niveau spaltet sich um ... auf` | Missing reflexive pronoun in an intransitive use. | high |
| H28 | error | `src/ch18_04.tex:182–183` — `spaltet ${}^{3}\mathrm{P}$ in die Niveaus ... auf` | `spaltet sich ${}^{3}\mathrm{P}$ in die Niveaus ... auf` | Missing reflexive pronoun in an intransitive use. | high |
| H29 | error | `strings/ch18_02.py:81` — `die radiale Verteilung mal dem Bohrschen Radius` | `die radiale Verteilung multipliziert mit dem Bohrschen Radius` | The multiplicands are not coordinated in the same case; this is the same recurring `mal`-plus-dative defect as in the prose. | high |

### B. Recurring objective pattern: `mal` plus a dative phrase

In these 17 sites, spoken-formula `mal` is followed by a dative noun phrase inherited from the surrounding construction. The result is not clean coordination of the multiplicands. Recasting with `Produkt aus … und …` or `multipliziert mit …` fixes both case and register. These are separate actionable sites, not a general style request to remove every occurrence of `mal`.

| ID | Location | Current wording | Proposed replacement | Rationale | Confidence |
|---|---|---|---|---|---|
| MLT01 | `src/ch10_02.tex:69` | `... selbst, mal der Ableitung von $-kt$` | `... selbst, multipliziert mit der Ableitung von $-kt$` | Removes malformed case coordination. | high |
| MLT02 | `src/ch10_03.tex:68` | `dieselbe Exponentialfunktion mal einer Konstante` | `dieselbe Exponentialfunktion, multipliziert mit einer Konstante` | `einer Konstante` cannot be the second nominative complement after `ist`. | high |
| MLT03 | `src/ch12_01.tex:114` | `gleich einem Transportkoeffizienten mal einem Gradienten` | `gleich dem Produkt aus einem Transportkoeffizienten und einem Gradienten` | Makes both factors parallel and preserves the dative after `gleich`. | high |
| MLT04 | `src/ch13_02.tex:494–495` | `die Zahl der Photonen mal der Impuls jedes einzelnen` | `das Produkt aus der Zahl der Photonen und dem Impuls jedes einzelnen` | The current nominative/dative mixture is ungrammatical. | high |
| MLT05 | `src/ch13_03_solutions.tex:93` | `...^{-2} mal der Ableitung von ...` | `...^{-2}, multipliziert mit der Ableitung von ...` | Removes malformed case coordination. | high |
| MLT06 | `src/ch16_02.tex:39–40` | `$p_x$ [ist] die Masse mal der Geschwindigkeit ...` | `$p_x$ ist das Produkt aus der Masse und der Geschwindigkeit ...` | The two factors currently have different cases. | high |
| MLT07 | `src/ch16_02.tex:74` | `die Länge des Griffs mal der Kraft mal dem Sinus des Winkels` | `das Produkt aus der Länge des Griffs, dem Betrag der Kraft und dem Sinus des Winkels` | All three factors need a parallel construction. | high |
| MLT08 | `src/ch16_02.tex:129–130` | `das Produkt zweier Komponenten mal dem Kreuzprodukt zweier Achsenpfeile` | `das Produkt zweier Komponenten, multipliziert mit dem Kreuzprodukt zweier Achsenpfeile` | Removes the mismatched dative continuation. | high |
| MLT09 | `src/ch16_02.tex:184–185` | `die [Einheit] einer Strecke mal einem Impuls` | `die [Einheit] des Produkts aus einer Strecke und einem Impuls` | The current genitive/dative sequence does not form a valid coordinated noun phrase. | high |
| MLT10 | `src/ch16_02.tex:311` | `eine Koordinate mal einer Ableitung nach einer Koordinate` | `das Produkt aus einer Koordinate und einer Ableitung nach einer Koordinate` | The current nominative/dative mixture is ungrammatical. | high |
| MLT11 | `src/ch16_02.tex:312` | `die Einheit ... mal der Einheit von $f$` | `das Produkt aus der Einheit ... und der Einheit von $f$` | Makes the factors parallel. | high |
| MLT12 | `src/ch16_02_solutions.tex:55` | `Der Impuls ist die Masse mal der Geschwindigkeit` | `Der Impuls ist das Produkt aus Masse und Geschwindigkeit` | The current predicate contains mixed cases. | high |
| MLT13 | `src/ch16_03.tex:176–178` | `eine Funktion von $\theta$ mal der normierten Ringfunktion ...` | `eine Funktion von $\theta$, multipliziert mit der normierten Ringfunktion ...` | Removes malformed case coordination. | high |
| MLT14 | `src/ch16_03_solutions.tex:19–20` | `das Integral von ... mal dem Flächenelement` | `das Integral von ..., multipliziert mit dem Flächenelement` | Removes malformed case coordination. | high |
| MLT15 | `src/ch17_01.tex:177` | `gleich der Exponentialfunktion mal der Ableitung ihres Exponenten` | `gleich der Exponentialfunktion, multipliziert mit der Ableitung ihres Exponenten` | Preserves the dative governed by `gleich` while clearly joining the factors. | high |
| MLT16 | `src/ch18_01_practice.tex:51` | `gleich $\Delta V$ mal der Wahrscheinlichkeit` | `gleich dem Produkt aus $\Delta V$ und der Wahrscheinlichkeit` | Removes the nominative/dative mismatch. | high |
| MLT17 | `src/ch18_04_solutions.tex:100` | `gleich $J$ mal einer Konstante` | `gleich dem Produkt aus $J$ und einer Konstante` | Removes the nominative/dative mismatch. | high |

## II. Medium-confidence fluency suggestions

These are genuinely actionable improvements, but the current wording remains understandable and is not always strictly ungrammatical. They should be reviewed rather than applied mechanically.

| ID | Current location and wording | Proposed replacement | Rationale | Confidence |
|---|---|---|---|---|
| S01 | `src/ch10_01.tex:152` — `multipliziert mit dem Faktor hoch Gesamtordnung minus eins` | `multipliziert mit der (Gesamtordnung minus eins)-ten Potenz des Faktors` | Avoids ambiguous spoken-formula syntax in continuous prose. | medium |
| S02 | `src/ch10_01_solutions.tex:10–11` — `doppelt so viel wie in (a)` | `doppelt so groß wie in (a)` | A numerical rate/value is conventionally `so groß`, not `so viel`. | medium |
| S03 | `src/ch10_02.tex:160–163` — `wobei die Dosis als sofort bei $t=0$ aufgenommen behandelt wird` | `unter der Annahme, dass die Dosis bei $t=0$ sofort aufgenommen wird` | Idiomatic alternative to the English-shaped `als … behandelt wird`. | medium |
| S04 | `src/ch10_02.tex:173–174` — `behandelt ... die Dosis als sofort bei $t=0$ aufgenommen` | `nimmt ... an, dass die Dosis bei $t=0$ sofort aufgenommen wird` | Same calque as S03 in the running prose. | medium |
| S05 | `src/ch10_02.tex:371–374` — `wenn der Reaktant etwas durchlaufen muss, das nur begrenzt verfügbar ist, ein Enzym oder die Plätze ...` | `wenn für die Umsetzung nur eine begrenzte Zahl von Enzymmolekülen oder Plätzen auf einer Katalysatoroberfläche zur Verfügung steht und alle bereits belegt sind` | A reactant does not naturally “pass through” an enzyme; the apposition also attaches uncertainly. | medium |
| S06 | `src/ch10_02.tex:414–418` — `zwischen den Langsamsten von ihnen und einem Gewohnheitstrinker` | `zwischen den langsamsten Menschen ohne Gewöhnung und einem Gewohnheitstrinker` | `von ihnen` has a weak, distant antecedent and leaves `die Langsamsten` underspecified. | medium |
| S07 | `src/ch10_02_solutions.tex:131–132` — `auf die zwei signifikanten Stellen der Geschwindigkeit ...` | `auf zwei signifikante Stellen gerundet also ...` | Supplies the omitted operation and avoids making the “significant places” belong to the rate. | medium |
| S08 | `src/ch10_03.tex:132–134` — `steigt ... auf den Gleichgewichtswert ... zu ... fällt er auf ihn zu` | `nähert sich ... dem Gleichgewichtswert von unten ...; ... nähert er sich ihm von oben` | `auf einen Wert zusteigen/zufallen` is readily understood but strongly mirrors English “rises/falls toward”. | medium |
| S09 | `src/ch10_03.tex:205` — `innerhalb der Zuverlässigkeit, die die Datenbewertung ... angibt` | `innerhalb des von der Datenbewertung ... angegebenen Unsicherheitsbereichs` | `Zuverlässigkeit` does not normally denote a numerical tolerance interval in German. English source: “within the reliability that the evaluation states”. | medium |
| S10 | `src/ch10_03.tex:269–270` — `Bei einem Temperatursprung heizt eine elektrische Entladung durch die Lösung diese ... auf` | `Bei einem Temperatursprung wird die Lösung durch eine elektrische Entladung ... aufgeheizt` | Removes the late demonstrative pronoun `diese` and the briefly ambiguous attachment of `durch die Lösung`. | medium |
| S11 | `src/ch10_03.tex:376–377` — `für irreversible Schritte erster Ordnung in Folge` | `für aufeinanderfolgende irreversible Schritte erster Ordnung` | `in Folge` is a stiff literal rendering of “in sequence”. | medium |
| S12 | `src/ch10_03.tex:514–515` — `Die Technetiumanteile ... ergeben sich zu ...` | `Die Technetiumanteile ... betragen ...` | `sich zu Werten ergeben` is possible mathematical shorthand, but `betragen` is more native here. | medium |
| S13 | `src/ch10_05.tex:289–290` — `mit dem Umrechnungsfaktor ... hoch Gesamtordnung minus eins, hier $\tfrac{1}{2}$` | `mit der (Gesamtordnung minus eins)-ten Potenz des Umrechnungsfaktors, hier der Potenz $\tfrac{1}{2}$` | Avoids spoken-formula syntax and makes the scope of the exponent explicit. | medium |
| S14 | `src/ch10_05_solutions.tex:154–157` — `innerhalb der Zuverlässigkeit, die die Datenbewertungen ... angeben` | `innerhalb der Unsicherheitsgrenzen, die die Datenbewertungen ... angeben` | Same collocational issue as S09. | medium |
| S15 | `src/ch11_01.tex:242–243` — `das Verhältnis des gemessenen zum vorhergesagten präexponentiellen Faktor` | `das Verhältnis des gemessenen präexponentiellen Faktors zum vorhergesagten` | The current ellipsis is grammatically recoverable but asymmetrical and briefly suggests that only the predicted quantity is a pre-exponential factor. | medium |
| S16 | `src/ch11_01.tex:569–571` — `weniger als die Stufe von ... auf die die Quelle ... rundet` | `kleiner als die Rundungsschrittweite von ..., auf die die Quelle ... rundet` | `Stufe` is too unspecific for the granularity of rounding. | medium |
| S17 | `src/ch11_02.tex:569–572` — `nahe an den Wert der DHPS` | `nahe am Wert der DHPS` | The static comparison is more idiomatically expressed with dative `am`. | medium |
| S18 | `src/ch13_01.tex:31` — `Die Boje, die ihr Anker an ihrem Platz hält` | `Die Boje, deren Anker sie an ihrem Platz hält` | The original is grammatical (`die` is the object), but it invites a garden-path reading in which `die` is initially taken as the subject. | medium |
| S19 | `src/ch14_04.tex:275–277` — `Die Gedankenexperimente ... hat Bohr jedes für sich beantwortet` | `Die Gedankenexperimente ... hat Bohr jeweils einzeln beantwortet` | The distributive `jedes für sich` is marked and heavier than necessary. | medium |
| S20a | `src/ch10_01.tex:19` — `gleich welchen Stoff wir beobachten` | `unabhängig davon, welchen Stoff wir beobachten` | `gleich welcher/welchen` repeatedly mirrors English “regardless of”; the replacement is neutral textbook German. | medium |
| S20b | `src/ch10_03.tex:354` — `gleich welcher Schritt der schnellere ist` | `unabhängig davon, welcher Schritt schneller ist` | Same recurring fluency issue. | medium |
| S20c | `src/ch16_01.tex:473–474` — `gleich welches $m_l$ es hat` | `unabhängig davon, welchen $m_l$-Wert es hat` | Same recurring fluency issue; `m_l-Wert` also supplies the natural head noun. | medium |
| S20d | `src/ch16_02.tex:235` — `ist dasselbe, gleich welcher Faktor zuerst wirkt` | `ist unabhängig davon dasselbe, welcher Faktor zuerst wirkt` | Same recurring fluency issue. | medium |
| S20e | `src/ch18_01.tex:12–13` — `kein Ansatz, gleich welcher Form, [hätte] unter $E_1$ herauskommen können` | `kein Ansatz hätte, unabhängig von seiner Form, einen Wert unter $E_1$ liefern können` | Removes both the “regardless” calque and the colloquial `unter ... herauskommen`. | medium |

## Recurring patterns

1. **Case leakage after `mal`.** The second multiplicand often inherits dative from `gleich`, `von`, or an earlier phrase while the first factor remains nominative/genitive. This is the largest new cluster (17 prose sites plus one string value). The safe editorial templates are `das Produkt aus X und Y` and `X, multipliziert mit Y`.
2. **Intransitive `aufspalten` without `sich`.** Six finding groups in Chapters 15, 17, and 18 use the transitive surface form even though the energy level itself is the subject. Add `sich`; retain the existing nonreflexive form where an explicit agent splits an explicit object.
3. **Literal motion-to-limit language.** `auf einen Wert zufallen/zusteigen` and `nahe an das Gleichgewicht kommen` preserve English spatial syntax. Prefer `sich einem Wert nähern`, `gegen einen Wert sinken`, or `dem Gleichgewicht nahekommen`.
4. **Agentive calques.** A section “measures” an increase, a factor “divides” quantities, and a measurement “sees” a step. German is clearer when the actual measurement/result is made the subject.
5. **Spoken formula syntax in prose.** `Faktor hoch Gesamtordnung minus eins` is intelligible but scope-ambiguous. `die (Gesamtordnung minus eins)-te Potenz` is clearer in edited prose.

## Methodology and runtime metadata

- Method: current German files were reread paragraph by paragraph; practices and solutions were included. Candidate wording was checked again at its current 1-based line. Matching English was opened only where meaning or a calque needed confirmation. The consolidated report was searched to remove all previously reported items.
- Deep-pass start timestamp: **not exposed by the runtime; not estimated**.
- First explicitly captured local timestamp during this pass: **2026-11-23 21:10:30 -05:00**.
- Review end timestamp (explicitly captured): **2026-11-23 21:19:36 -05:00**.
- Instrumented interval between those two captures: **00:09:06**. This is **not** the full pass duration because the first capture occurred after work had begun.
- Full elapsed wall time: **not exposed by the runtime; not estimated**.
- Model identifier: **not exposed by the runtime**.
- Reasoning-effort setting: **not exposed by the runtime**.
- Token counts: **not exposed by the runtime**.

## Authorization boundary

This report is an audit artifact only. It does not authorize edits to the textbook source. The source tree remained strictly read-only throughout this pass.
