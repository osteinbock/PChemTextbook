# German deep second pass: Chapters 19–27 and global recurring patterns

Date: 2026-11-23  
Source examined read-only: `translations\de`  
English comparison source: `book`

## Result at a glance

This report contains only findings that were not already present in either:

- `OpenPChem_German_Language_Audit_for_Claude_2026-11-23.md`; or
- the retained queue in `german_deep_QA_ch10_18.md` (in particular H18–H20, H24–H29, MLT02, and MLT06–MLT13).

I found **57 high-confidence actionable locations** and **one medium-confidence suggestion**. The largest genuinely new family is incorrect case parallelism in mathematical phrases with `mal`. That family was checked context by context: forms governed by `gleich`, `von`, `zu`, `proportional zu`, or another governing expression were excluded, as were already-retained MLT findings. Transitive uses of `aufspalten` were likewise excluded from the reflexive family.

Severity labels mean:

- **error** — broken grammar or an attachment/operation that can give the wrong meaning;
- **should-fix** — clear, current language or locked-style defect whose meaning remains recoverable;
- **suggestion** — useful revision, but the current form remains understandable.

## A. Missing reflexive pronoun in intransitive `mischen`, `aufspalten`, and `auffächern`

In all eight entries below, the grammatical subject undergoes the change itself. Standard German therefore requires `sich`. Agentive/transitive clauses such as `Die Kopplung spaltet das Niveau auf` were deliberately not changed.

| Severity | Location | Current German | Proposed replacement | Rationale | Confidence |
|---|---|---|---|---|---|
| should-fix | `strings/ch18_04.py:57` | `Gepunktete Linien fächern von ihr zu drei Termen ... auf` | `Gepunktete Linien fächern sich von ihr zu drei Termen ... auf` | The lines themselves fan out; intransitive `auffächern` is reflexive here. | high |
| should-fix | `src/ch19_03.tex:68` | `die beiden Orbitale können nicht mischen` | `die beiden Orbitale können sich nicht mischen` | The orbitals mix with one another; English has “the two orbitals cannot mix.” | high |
| should-fix | `src/ch19_03.tex:125` | `Das Paar ... mischt auf dieselbe Weise.` | `Das Paar ... mischt sich auf dieselbe Weise.` | Intransitive mutual mixing requires `sich`. | high |
| should-fix | `src/ch22_03.tex:53` | `jede Schwingungsbande spaltet in eine Folge von Linien auf` | `jede Schwingungsbande spaltet sich in eine Folge von Linien auf` | The band is the entity that splits. | high |
| should-fix | `src/ch22_04.tex:43` | `Die Infrarotbande von HCl spaltet in zwei Kämme ... auf` | `Die Infrarotbande von HCl spaltet sich in zwei Kämme ... auf` | The band is the entity that splits. | high |
| should-fix | `src/ch24_01.tex:5` | `dessen Niveaus in einem Feld aufspalten` | `dessen Niveaus sich in einem Feld aufspalten` | The levels split; there is no expressed external agent. | high |
| should-fix | `src/ch24_03.tex:373–374` | `und in einem Feld $B$ spalten auch seine beiden Spinzustände auf` | `und in einem Feld $B$ spalten sich auch seine beiden Spinzustände auf` | The spin states are the intransitive subject. | high |
| should-fix | `strings/ch24_01.py:42–43` | `Die beiden Niveaus ... fächern proportional zum Feld auf` | `Die beiden Niveaus ... fächern sich proportional zum Feld auf` | Intransitive `auffächern` requires `sich`. | high |

## B. Additional true case mismatches after mathematical `mal`

`mal` is a conjunction/operator, not a preposition that independently licenses dative. The following entries genuinely switch case between parallel factors. Valid governed datives were excluded: for example, `gleich der Exponentialfunktion mal der Ableitung`, `von ... mal ...`, and `proportional zur Besetzung ... mal der Häufigkeit` can place the whole product phrase under one governor.

| Severity | Location | Current German | Proposed replacement | Rationale | Confidence |
|---|---|---|---|---|---|
| should-fix | `src/ch00_01.tex:23–24` | `als Zahl zwischen 1 und 10, die Mantisse, mal einer Zehnerpotenz` | `als Produkt aus einer Zahl zwischen 1 und 10, der Mantisse, und einer Zehnerpotenz` | `als` does not license a dative second factor; the product recast removes the mismatch. | high |
| should-fix | `src/ch00_01_solutions.tex:9` | `Die Strecke ist die Lichtgeschwindigkeit mal der Zeit` | `Die Strecke ist das Produkt aus Lichtgeschwindigkeit und Zeit` | Copular predicate begins in nominative but switches to dative `der Zeit`. | high |
| should-fix | `src/ch00_01_solutions.tex:28` | `Die Zahl der Moleküle ist die Stoffmenge mal der Avogadro-Konstante` | `Die Zahl der Moleküle ist das Produkt aus Stoffmenge und Avogadro-Konstante` | Copular predicate begins in nominative but switches case in the second factor. | high |
| should-fix | `src/ch00_01_solutions.tex:87` | `die Energie ist also ... mal dieser Zeit` | `die Energie ist also ... multipliziert mit dieser Zeit` | Copular predicate has no dative governor for `dieser Zeit`. | high |
| should-fix | `src/ch00_03_solutions.tex:40` | `Das Gewicht der Luft ist der Druck mal dieser Fläche` | `Das Gewicht der Luft ist das Produkt aus Druck und dieser Fläche` | `der Druck` is nominative, whereas `dieser Fläche` is dative. | high |
| should-fix | `src/ch01_02.tex:278–279` | `gleich der Ableitung der ersten mal der zweiten plus der ersten mal der Ableitung der zweiten` | `gleich dem Produkt aus der Ableitung der ersten Funktion und der zweiten Funktion plus dem Produkt aus der ersten Funktion und der Ableitung der zweiten Funktion` | The ellipses after `mal` leave nonparallel cases and obscure the two products. | high |
| should-fix | `src/ch06_02_solutions.tex:114–116` | `um mehr als die molare Standardentropie ... mal dem Schritt` | `um mehr als das Produkt aus der molaren Standardentropie ... und dem Schritt` | The whole complement of `um` is accusative; `dem Schritt` incorrectly switches to dative. | high |
| should-fix | `src/ch07_02.tex:303–305` | `Die Zahl der Moleküle $N$ ist die Stoffmenge $n$ mal der Avogadro-Konstante` | `Die Zahl der Moleküle $N$ ist das Produkt aus der Stoffmenge $n$ und der Avogadro-Konstante` | Copular predicate begins in nominative and switches case. | high |
| should-fix | `src/ch08_04_solutions.tex:89–90` | `muss der Quotient der Stoffmengenanteile mal dem Druckfaktor ... gleich ... sein` | `muss das Produkt aus dem Quotienten der Stoffmengenanteile und dem Druckfaktor ... gleich ... sein` | The product is the nominative subject of `muss ... gleich sein`; only the second factor is dative. | high |
| should-fix | `src/ch11_03.tex:240` | `schreiben wir jede Konzentration als Konzentrationseinheit mal ihrem skalierten Wert` | `schreiben wir jede Konzentration als Produkt aus der Konzentrationseinheit und ihrem skalierten Wert` | The predicative `als` phrase does not license the isolated dative `ihrem`. | high |
| should-fix | `src/ch19_04.tex:83–85` | `ein gewichteter Mittelwert, die Ladung des Elektrons mal dem Anteil, der sich dort befindet` | `ein gewichteter Mittelwert: das Produkt aus der Ladung des Elektrons und dem Anteil, der sich dort befindet` | Nominative apposition `die Ladung` is followed by dative `dem Anteil`. | high |
| should-fix | `src/ch21_03.tex:187–188` | `Der Charakter ... ist die Anzahl der unbewegten Atome mal diesem Beitrag.` | `Der Charakter ... ist das Produkt aus der Anzahl der unbewegten Atome und diesem Beitrag.` | Copular predicate switches from nominative `die Anzahl` to dative `diesem Beitrag`. | high |
| should-fix | `src/ch21_03.tex:255` | `Der Integrand hat dann den Symmetrietyp der Normalschwingung mal dem von $x$, $y$ oder $z$` | `Der Symmetrietyp des Integranden ist dann das Produkt aus dem Symmetrietyp der Normalschwingung und dem von $x$, $y$ oder $z$` | Accusative `den Symmetrietyp` is followed by dative `dem`; the recast also names the group-theoretical product clearly. | high |
| should-fix | `src/ch22_03.tex:484–485` | `$hc$ mal dieser Wellenzahl ist eine Energie pro Molekül` | `Das Produkt aus $hc$ und dieser Wellenzahl ist eine Energie pro Molekül` | The subject begins with uninflected `$hc$`, but `dieser Wellenzahl` is an ungoverned dative. | high |
| should-fix | `src/ch22_04.tex:73–74` | `jede ist die Zahl der Zustände des Niveaus, $2J+1$, mal seinem Boltzmann-Faktor` | `jede ist das Produkt aus der Zahl der Zustände des Niveaus, $2J+1$, und seinem Boltzmann-Faktor` | Copular predicate begins in nominative and switches to dative `seinem`. | high |
| should-fix | `src/ch23_01_solutions.tex:133–134` | `Das Produkt ist eine Gauß-Funktion, deren Mitte ... liegt, mal der Konstante ...` | `Das Produkt ist eine mit der Konstante ... multiplizierte Gauß-Funktion, deren Mitte ... liegt.` | Nominative predicate `eine Gauß-Funktion` is followed by an ungoverned dative. | high |
| should-fix | `src/ch23_03_solutions.tex:117–119` | `der Exponent, $\sigma$ mal der Zahl der Moleküle pro $\mathrm{cm^2}$` | `der Exponent, das Produkt aus $\sigma$ und der Zahl der Moleküle pro $\mathrm{cm^2}$` | The nominative apposition switches to dative `der Zahl`. | high |
| should-fix | `src/ch24_02_solutions.tex:9–10` | `Eine Verschiebung in Hertz ist $\delta$ in ppm mal der Spektrometerfrequenz in MHz` | `Eine Verschiebung in Hertz ist das Produkt aus $\delta$ in ppm und der Spektrometerfrequenz in MHz` | Copular predicate has no dative governor for the second factor. | high |
| should-fix | `src/ch24_02_solutions.tex:64–65` | `Der Abstand in Hertz ist der Unterschied in $\delta$ mal der Spektrometerfrequenz in MHz` | `Der Abstand in Hertz ist das Produkt aus dem Unterschied in $\delta$ und der Spektrometerfrequenz in MHz` | Nominative `der Unterschied` is followed by dative `der Spektrometerfrequenz`. | high |
| should-fix | `src/ch25_04.tex:214–216` | `das liefert den Faktor ... mal der Ableitung ..., also mal ...` | `das liefert den Faktor ..., multipliziert mit der Ableitung ..., also mit ...` | Accusative `den Faktor` is followed by dative `der Ableitung`. | high |
| should-fix | `src/ch26_01.tex:331` | `Der Logarithmus einer Potenz ist der Exponent mal dem Logarithmus` | `Der Logarithmus einer Potenz ist das Produkt aus dem Exponenten und dem Logarithmus` | Nominative `der Exponent` is followed by dative `dem Logarithmus`. | high |
| should-fix | `src/ch26_03.tex:5–7` | `ist ein Quotient molarer Standardzustandssummen mal einem Boltzmann-Faktor` | `ist das Produkt aus einem Quotienten molarer Standardzustandssummen und einem Boltzmann-Faktor` | Nominative predicate `ein Quotient` is followed by dative `einem Boltzmann-Faktor`. | high |
| should-fix | `src/ch26_03.tex:20–21` | `machen ... aus $K$ einen Quotienten von Zustandssummen mal einem einzigen Boltzmann-Faktor` | `machen ... aus $K$ das Produkt aus einem Quotienten von Zustandssummen und einem einzigen Boltzmann-Faktor` | Accusative `einen Quotienten` is followed by dative `einem ... Faktor`. | high |
| should-fix | `src/ch26_03.tex:77–79` | `Die freie Enthalpie pro Molekül ist demnach $-k_\mathrm{B}T$ mal dem Logarithmus von $q/N$` | `Die freie Enthalpie pro Molekül ist demnach das Produkt aus $-k_\mathrm{B}T$ und dem Logarithmus von $q/N$` | Copular predicate has no dative governor for `dem Logarithmus`. | high |
| should-fix | `src/ch27_01.tex:122–124` | `Die Reaktionsgeschwindigkeit ist ... die Teilchendichte der Komplexe mal der Häufigkeit, mit der ...` | `Die Reaktionsgeschwindigkeit ist das Produkt aus der Teilchendichte der Komplexe und der Häufigkeit, mit der ...` | Nominative `die Teilchendichte` is followed by dative `der Häufigkeit`. | high |
| should-fix | `src/ch27_01.tex:540–544` | `formulierte ... als Produkt: die Wahrscheinlichkeit ..., mal der Geschwindigkeit, mit der ...` | `formulierte die Geschwindigkeit einer Reaktion als Produkt aus der Wahrscheinlichkeit ... und der Geschwindigkeit, mit der ...` | The colon introduces nominative `die Wahrscheinlichkeit`, then switches to dative. | high |
| should-fix | `src/ch27_02.tex:39–41` | `$K^\ddagger$ ist die Zustandssumme des Komplexes, geteilt durch die der beiden Reaktanten, jeweils pro Volumeneinheit, mal dem Boltzmann-Faktor ...` | `Für eine bimolekulare Reaktion in der Gasphase erhält man $K^\ddagger$, indem man die jeweils pro Volumeneinheit genommene Zustandssumme des Komplexes durch die entsprechenden Zustandssummen der beiden Reaktanten teilt und mit dem Boltzmann-Faktor $\exp[-\Delta^\ddagger E_0/(RT)]$ multipliziert.` | The copular predicate leaves `dem Boltzmann-Faktor` without a dative governor; the recast also fixes the attachment unambiguously. | high |

## C. Malformed factor-per-step and spoken-denominator phrasing

| Severity | Location | Current German | Proposed replacement | Rationale | Confidence |
|---|---|---|---|---|---|
| should-fix | `src/ch25_01_practice.tex:73` | `dass die Besetzungen wieder um einen Faktor pro Schritt abnehmen` | `dass die Besetzungen von Schritt zu Schritt wieder jeweils um denselben Faktor abnehmen` | `einen Faktor pro Schritt` is a literal, underspecified rendering of “one factor per step”; the result is a constant ratio. | high |
| should-fix | `src/ch25_01_solutions.tex:139–140` | `Die Besetzungen ... nehmen pro Schritt um einen Faktor ab.` | `Die Besetzungen ... nehmen von Schritt zu Schritt jeweils um denselben Faktor ab.` | Same malformed factor/step relation as in the exercise. | high |
| error | `src/ch06_03.tex:62–64` | `Joule pro Mol, geteilt durch Kelvin mal Kubikmeter pro Mol` | `Joule pro Mol, geteilt durch das Produkt aus Kelvin und Kubikmeter pro Mol` | The current wording can be parsed as division by kelvin followed by multiplication; the intended denominator is `T\Delta V`. | high |
| error | `src/ch08_02.tex:237–239` | `$\mathrm{J\,mol^{-1}}$, geteilt durch $\mathrm{J\,K^{-1}\,mol^{-1}}$ mal $\mathrm{K^2}$` | `$\mathrm{J\,mol^{-1}}$, geteilt durch das Produkt aus $\mathrm{J\,K^{-1}\,mol^{-1}}$ und $\mathrm{K^2}$` | The current spoken order suggests multiplication after division, although the formula divides by `RT^2`. | high |
| error | `strings/ch22_01.py:54–56` | `die Konzentration, die daraus folgt, A geteilt durch Epsilon mal L` | `die daraus folgende Konzentration, A geteilt durch das Produkt aus Epsilon und L` | Beer–Lambert gives `A/(\varepsilon L)`; current spoken syntax can mean `(A/\varepsilon)L`. | high |

## D. Literal figure labels need quotation marks

| Severity | Location | Current German | Proposed replacement | Rationale | Confidence |
|---|---|---|---|---|---|
| should-fix | `src/ch17_03.tex:102` | `Teilbild a, beschriftet mit erwartet` | `Teilbild a, mit „erwartet“ beschriftet` | `erwartet` is literal label text, not an inflected complement of `mit`. | high |
| should-fix | `src/ch17_03.tex:103` | `Teilbild b, beschriftet mit beobachtet` | `Teilbild b, mit „beobachtet“ beschriftet` | `beobachtet` is literal label text. | high |
| should-fix | `strings/ch23_01.py:60–61` | `der Bereich ... ist schattiert und mit sichtbar beschriftet` | `der Bereich ... ist schattiert und mit „sichtbar“ beschriftet` | The adjective is the literal figure label; German quotation marks remove the case clash. | high |
| error | `src/ch27_01.tex:85–87` | `ein tieferer Boden ..., der mit Produkte beschriftet ist` | `ein tieferer Boden ..., der mit „Produkte“ beschriftet ist` | Without quotation marks, `mit Produkte` is ungrammatical. English explicitly says “labeled products” (`book/src/ch27_01.tex:79`). | high |

## E. Other syntax, attachment, and idiom defects

| Severity | Location | Current German | Proposed replacement | Rationale | Confidence |
|---|---|---|---|---|---|
| error | `src/ch19_03_practice.tex:43–45` | `dass die beiden Reihenfolgen $\mathrm{N_2}$ dieselbe Bindungsordnung ... geben, sodass ... keine der beiden Eigenschaften sie unterscheiden kann` | `dass die beiden Reihenfolgen für $\mathrm{N_2}$ dieselbe Bindungsordnung und denselben Magnetismus ergeben, sodass sich die beiden Reihenfolgen beim Stickstoff anhand keiner der beiden Eigenschaften unterscheiden lassen` | `Reihenfolgen N₂` lacks the needed relation, and `sie` is ambiguous. English says “the two orders give N₂ ... neither property can tell them apart” (`book/src/ch19_03_practice.tex:39–40`). | high |
| error | `strings/ch20_01.py:49–50` | `treffen sich die beiden oberen, 1b1 und 3a1, bei einer Energie, den beiden nichtbindenden p-Orbitalen des Atoms A` | `treffen sich die beiden oberen Kurven 1b1 und 3a1 auf dem gemeinsamen Energieniveau der beiden nichtbindenden p-Orbitale des Atoms A` | The dative apposition after `bei einer Energie` does not integrate syntactically. English: “meet at one energy, the two nonbonding p orbitals” (`book/compute/ch20/ch20_01.py:346–347`). | high |
| should-fix | `strings/ch23_02.py:64–65` | `Von dort führen ein gerader ... Pfeil nach unten und ein gewellter Pfeil ... nach S₀.` | `Von dort führt ein gerader, mit Phosphoreszenz beschrifteter Pfeil nach unten zu S₀; ein gewellter Pfeil mit der Beschriftung ISC führt ebenfalls zu S₀.` | The current final destination attaches most readily only to the second arrow. English explicitly says both arrows lead to S₀ (`book/compute/ch23/ch23_02.py:334–335`). | high |
| should-fix | `strings/ch24_03.py:54–56` | `Zwei berechnete Teilbilder, bei #0 T in einem Koordinatensystem, das sich ... dreht.` | `Die Abbildung zeigt zwei berechnete Teilbilder bei #0 T in einem Koordinatensystem, das sich ... dreht.` | The initial long-description sentence is a comma-detached fragment with no finite verb. | high |
| error | `src/ch26_02.tex:162–166` | `Gesucht ist die molare Standardentropie ..., allein aus seiner molaren Masse ... berechnet, und ihr Vergleich mit dem tabellierten Wert ...` | `Berechnen Sie die molare Standardentropie von Argon bei \SI{\val{s262-T}}{\kelvin} allein aus seiner molaren Masse, \SI{\val{s262-ar-M}}{\gram\per\mole}, und vergleichen Sie das Ergebnis mit dem tabellierten Wert $(\val{s262-ar-tab}\pm\val{s262-ar-unc})~\mathrm{J\,K^{-1}\,mol^{-1}}$.` | Singular `Gesucht ist` cannot coordinate the entropy and `ihr Vergleich`; the nested participle also attaches poorly. English asks two direct questions (`book/src/ch26_02.tex:153–155`). | high |
| should-fix | `strings/ch23_01.py:66` | `Oberhalb von #14 nm ist die Kurve nur noch Rauschen der Grundlinie um null` | `Oberhalb von #14 nm zeigt die Kurve nur noch Grundlinienrauschen um null` | The category copula is awkward, and the ordinary technical compound should be written together. | high |
| error | `backmatter/strings_back.py:147–148` | `einige Tabellen [stellen] die Werte nebeneinander, die sich zu vergleichen lohnt` | `einige Tabellen [stellen] Werte nebeneinander, deren Vergleich sich lohnt` | The values do not reflexively compare themselves; the impersonal `es lohnt sich, sie zu vergleichen` has been calqued into a malformed relative clause. | high |
| should-fix | `backmatter/strings_back.py:170–173` | `Die meisten Verbindungen liegen in der Enthalpie unter ihren Elementen und freie Atome weit darüber` | `Die meisten Verbindungen haben eine niedrigere Enthalpie als ihre Elemente, während freie Atome eine weit höhere Enthalpie aufweisen` | `in der Enthalpie unter ... liegen` is a literal spatial rendering of English “lie below ... in enthalpy,” not idiomatic German prose. | high |

## F. Locked terminology and compound spelling

The termbase locks `straight line` to **Gerade** and explicitly rejects `gerade Linie`. Where the source says “almost,” the safest German is a near-linear curve rather than an exact `Gerade`. The style guide also requires ordinary technical compounds to be written together unless a name, formula, or symbol justifies a hyphen.

| Severity | Location | Current German | Proposed replacement | Rationale | Confidence |
|---|---|---|---|---|---|
| should-fix | `strings/ch06_02.py:37–38` | `Zwei fast gerade Linien fallen ...` | `Zwei nahezu geradlinige Kurven fallen ...` | Avoids the termbase-forbidden `gerade Linie` while preserving that the curves are only approximately straight. | high |
| should-fix | `strings/ch11_02.py:74–75` | `Die gestrichelte Kurve ... ist eine fast gerade Linie nahe der Achse` | `Die gestrichelte Kurve ... verläuft nahe der Achse nahezu geradlinig` | Same locked-term violation; the recast preserves the approximation. | high |
| should-fix | `src/ch07_02.tex:379` | `Hydrogencarbonat-Ionen` | `Hydrogencarbonationen` | Ordinary technical compound; the book already uses `Hydrogencarbonation` in `src/ch08_03_solutions.tex:121`. | high |
| should-fix | `src/ch11_03.tex:393` | `Cer-Ionen` | `Cerionen` | Ordinary technical compound; no name, formula, or symbol requires a hyphen. | high |
| should-fix | `src/ch20_02_practice.tex:25–26` | `Cyclopentadienyl-Anion` | `Cyclopentadienylanion` | Ordinary technical compound under the house rule. | high |

## G. Medium-confidence suggestion

| Severity | Location | Current German | Proposed replacement | Rationale | Confidence |
|---|---|---|---|---|---|
| suggestion | `src/ch25_01.tex:458–460` | `Die sieben Moleküle ..., mit ihrem Faktor ... pro Stufe, waren zu wenige, um den Faktor ... zu zeigen.` | `Die sieben Moleküle ..., deren Besetzungen von Stufe zu Stufe um den Faktor ... abnahmen, waren zu wenige, um den Faktor ... zu zeigen.` | `mit ihrem Faktor ... pro Stufe` is compressed translationese, but the intended constant ratio is recoverable; therefore this is not promoted to the high-confidence queue. | medium |

## Coverage and negative findings

- Re-read the current prose in every German Chapter 19–27 source file, including practice and solution files.
- Re-checked all `src/frontmatter_*.tex`, all German backmatter string files, and late user-facing string modules.
- Ran book-wide sibling searches for intransitive `mischen`/`aufspalten`/`auffächern`, malformed `mal` case, `pro`/factor wording, spoken products in denominators, literal-label syntax, forbidden `gerade Linie`, and hyphenated ion compounds.
- Compared English originals where they established a mistranslation or attachment.
- No **new** high-confidence front-matter defect survived the conservative threshold. Existing FM findings and open front-matter editorial decisions were not repeated.
- No new display-sentence-bracketing defect survived. `src/ch19_04.tex:249–258` and `src/ch26_01.tex:74–80` were already adjudicated/reported elsewhere and are not duplicated here.
- B21/B23 and the deliberately open Chapter 21–27 terminology/editorial decisions were excluded.
- The `mal` scan intentionally rejected apparent hits whose whole product is legitimately governed by `gleich`, `von`, `zu`, or `proportional zu`. It also excluded retained MLT02 and MLT06–MLT13 from the Chapter 10–18 QA.
- The reflexive scan intentionally rejected transitive clauses with an expressed splitter and excluded all retained H18–H20 and H24–H28 locations.

## Recurring patterns

1. **English intransitives copied without German `sich`** remain in eight new locations, including long descriptions.
2. **Case after mathematical `mal`** is inconsistent. Twenty-seven additional true mismatches remain after governing-case and duplicate checks; many superficially similar strings are in fact grammatical and should not be changed mechanically.
3. **Spoken denominator grouping** needs `das Produkt aus ... und ...` whenever multiplication belongs inside the denominator.
4. **Literal visual labels** need German quotation marks so uninflected label text is not mistaken for a case-governed complement.
5. **Generated long descriptions** contain several of the clearest residual calques, so future language QA should include `strings/*.py`, not only TeX prose.

## Methodology and runtime metadata

- Deep-pass start timestamp (local): **not captured before the first deep-pass action; the runtime does not expose the turn start timestamp**.
- Deep-pass end timestamp (local): **2026-11-23 21:41:26 -05:00**.
- Elapsed wall time: **not exposed and cannot be derived without estimating because the start timestamp was not captured; not estimated**.
- Exposed model description: **Codex, an agent based on GPT-5**.
- Exact deployment/model identifier: **not exposed**.
- Reasoning-effort setting: **not exposed**.
- Token counts: **not exposed**.
- Source-tree writes under `OpenPChemTextbook2026`: **0**.

