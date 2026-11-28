# Adversarial QA: German deep pass, Chapters 19–27 and global patterns

## Verdict

I reopened every one of the 57 high-confidence candidate locations in the current German source and checked the named comparison reports. I also reviewed the one original medium-confidence suggestion.

Counting each original decision row as one finding group and each cited file/range as one concrete site, the verified queue is:

- **48 high-confidence groups / 48 sites**: 44 KEEP and 4 MODIFY while remaining high.
- **2 medium-confidence groups / 2 sites**: one original medium item kept, plus one former high item downgraded.
- **8 original high-confidence groups / 8 sites dropped**.
- **50 actionable groups / 50 sites in total**.

The eight drops consist of one false positive under the governing-case test for <i>mal</i>, four direct duplicates of <code>german_crossbook_microaudit.md</code>, and three constructions that do not clear the high-confidence language threshold. No exact retained location duplicates <code>OpenPChem_German_Language_Audit_for_Claude_2026-11-23.md</code> or <code>german_deep_QA_ch10_18.md</code>.

Decision meanings:

- **KEEP** — retain the original severity, confidence, and proposed replacement.
- **MODIFY** — retain the finding only with the corrected range, replacement, or confidence stated here.
- **DROP** — omit it from the new queue, either because it is already reported or because the current wording is not a defensible defect at the claimed level.

## Governing-case test for <i>mal</i>

The test from the Chapter 10–18 QA is controlling:

1. <i>mal</i> is an operator/conjunction and does not itself assign dative.
2. A governor outside the multiplication may license the entire phrase. Most importantly, <i>gleich</i> takes dative; <i>von</i>, <i>zu</i>, and <i>proportional zu</i> can likewise govern a complete product phrase.
3. Predicate nominatives, accusative objects, <i>als</i> complements agreeing with an accusative object, and nominative appositions expose a real mismatch when only the second factor is morphologically dative.
4. An uninflected symbol does not by itself reveal case. The case required by the whole clause must still be established before judging the marked second factor.

Applying that test drops B06 below. The other 26 proposed <i>mal</i> corrections remain genuine: their marked dative factor has no external dative governor.

## A. Intransitive <i>mischen</i>, <i>aufspalten</i>, and <i>auffächern</i>

Current book usage consistently distinguishes transitive clauses with an expressed agent from intransitive clauses in which the subject undergoes the change. All eight sites below require <i>sich</i>.

| ID | Location | Decision | Adversarial result / final action |
|---|---|---|---|
| A01 | <code>strings/ch18_04.py:57</code> | **KEEP high** | The dotted lines themselves fan out. Retain <i>fächern sich … auf</i>. This is a separate long-description site from the already-consolidated alt-text occurrence at line 46. |
| A02 | <code>src/ch19_03.tex:68</code> | **KEEP high** | The two orbitals undergo mutual mixing. Retain <i>können sich nicht mischen</i>. |
| A03 | <code>src/ch19_03.tex:125</code> | **KEEP high** | The orbital pair is the intransitive subject. Retain <i>mischt sich auf dieselbe Weise</i>. |
| A04 | <code>src/ch22_03.tex:53</code> | **KEEP high** | The vibrational band splits. Retain <i>spaltet sich in eine Folge von Linien auf</i>. |
| A05 | <code>src/ch22_04.tex:43</code> | **KEEP high** | The HCl infrared band splits. Retain <i>spaltet sich in zwei Kämme … auf</i>. |
| A06 | <code>src/ch24_01.tex:5</code> | **KEEP high** | The levels split in a field. Retain <i>dessen Niveaus sich in einem Feld aufspalten</i>. |
| A07 | <code>src/ch24_03.tex:373–374</code> | **KEEP high** | The two spin states split. Retain <i>spalten sich auch seine beiden Spinzustände auf</i>. |
| A08 | <code>strings/ch24_01.py:42–43</code> | **KEEP high** | The two plotted levels fan out. Retain <i>fächern sich proportional zum Feld auf</i>. |

Result: **8 high groups / 8 sites retained**.

## B. Mathematical products with <i>mal</i>

| ID | Location | Decision | Adversarial result / final action |
|---|---|---|---|
| B01 | <code>src/ch00_01.tex:23–24</code> | **KEEP high** | <i>als</i> agrees with accusative <i>sie</i>; it does not license isolated dative <i>einer Zehnerpotenz</i>. Retain the <i>als Produkt aus … und …</i> recast. |
| B02 | <code>src/ch00_01_solutions.tex:9</code> | **KEEP high** | Predicate nominative <i>die Lichtgeschwindigkeit</i> cannot switch to dative <i>der Zeit</i>. Retain <i>das Produkt aus Lichtgeschwindigkeit und Zeit</i>. |
| B03 | <code>src/ch00_01_solutions.tex:28</code> | **KEEP high** | Predicate nominative followed by an ungoverned dative. Retain <i>das Produkt aus Stoffmenge und Avogadro-Konstante</i>. |
| B04 | <code>src/ch00_01_solutions.tex:87</code> | **KEEP high** | The copular predicate supplies no dative governor for <i>dieser Zeit</i>. Retain <i>multipliziert mit dieser Zeit</i>. |
| B05 | <code>src/ch00_03_solutions.tex:40</code> | **KEEP high** | Nominative <i>der Druck</i> is followed by dative <i>dieser Fläche</i>. Retain <i>das Produkt aus Druck und dieser Fläche</i>. |
| B06 | <code>src/ch01_02.tex:278–279</code> | **DROP** | <i>gleich</i> governs the complete product expression in dative. The parallel factors are therefore licensed: <i>gleich der Ableitung … mal der zweiten … plus der ersten … mal der Ableitung …</i>. The proposed product expansion is possible polish, not a case correction. |
| B07 | <code>src/ch06_02_solutions.tex:114–116</code> | **KEEP high** | <i>um</i> requires accusative for the amount of change; <i>dem Schritt</i> has no dative governor. Retain <i>um mehr als das Produkt aus … und dem Schritt</i>. |
| B08 | <code>src/ch07_02.tex:303–305</code> | **KEEP high** | Predicate nominative <i>die Stoffmenge</i> switches to dative <i>der Avogadro-Konstante</i>. Retain the product recast. |
| B09 | <code>src/ch08_04_solutions.tex:89–90</code> | **KEEP high** | The product is the nominative subject of <i>muss … gleich … sein</i>. The later <i>gleich</i> governs its right-hand complement, not the preceding subject, so it does not license <i>dem Druckfaktor</i>. Retain <i>das Produkt aus dem Quotienten … und dem Druckfaktor</i>. |
| B10 | <code>src/ch11_03.tex:240</code> | **KEEP high** | The <i>als</i> complement agrees with accusative <i>jede Konzentration</i>; isolated dative <i>ihrem skalierten Wert</i> is mismatched. Retain the product recast. |
| B11 | <code>src/ch19_04.tex:83–85</code> | **KEEP high** | The nominative explanatory apposition changes to dative at the second factor. Retain <i>ein gewichteter Mittelwert: das Produkt aus … und …</i>. |
| B12 | <code>src/ch21_03.tex:187–188</code> | **KEEP high** | The multiplication phrase is the nominative predicate; <i>diesem Beitrag</i> is ungoverned. Retain the product recast. |
| B13 | <code>src/ch21_03.tex:254–255</code> | **MODIFY range, retain high** | The defect and original replacement are sound, but the current phrase begins on line 254, not line 255 alone. Final range: **254–255**. |
| B14 | <code>src/ch22_03.tex:484–485</code> | **KEEP high** | The subject is the product <i>hc</i> × wavenumber; the marked dative has no governor. Retain <i>Das Produkt aus hc und dieser Wellenzahl …</i>. |
| B15 | <code>src/ch22_04.tex:73–74</code> | **KEEP high** | Predicate nominative <i>die Zahl</i> switches to dative <i>seinem Boltzmann-Faktor</i>. Retain the product recast. |
| B16 | <code>src/ch23_01_solutions.tex:133–134</code> | **KEEP high** | Predicate nominative <i>eine Gauß-Funktion</i> is followed by ungoverned dative <i>der Konstante</i>. Retain the proposed <i>eine mit der Konstante … multiplizierte Gauß-Funktion</i> recast. |
| B17 | <code>src/ch23_03_solutions.tex:117–119</code> | **KEEP high** | The nominative apposition defining the exponent has no dative governor for <i>der Zahl</i>. Retain <i>der Exponent, das Produkt aus σ und der Zahl …</i>. |
| B18 | <code>src/ch24_02_solutions.tex:9–10</code> | **KEEP high** | The copular predicate supplies no dative governor. Retain <i>das Produkt aus δ in ppm und der Spektrometerfrequenz in MHz</i>. |
| B19 | <code>src/ch24_02_solutions.tex:64–65</code> | **KEEP high** | Nominative <i>der Unterschied</i> switches to dative <i>der Spektrometerfrequenz</i>. Retain the product recast. |
| B20 | <code>src/ch25_04.tex:214–216</code> | **KEEP high** | Accusative object <i>den Faktor</i> is followed by ungoverned dative <i>der Ableitung</i>. Retain <i>multipliziert mit der Ableitung …, also mit …</i>. |
| B21 | <code>src/ch26_01.tex:331–332</code> | **MODIFY range, retain high** | The case finding and product replacement are sound; the sentence continues on line 332. Final range: **331–332**. |
| B22 | <code>src/ch26_03.tex:5–7</code> | **KEEP high** | Predicate nominative <i>ein Quotient</i> switches to dative <i>einem Boltzmann-Faktor</i>. Retain <i>das Produkt aus einem Quotienten … und einem Boltzmann-Faktor …</i>. |
| B23 | <code>src/ch26_03.tex:20–21</code> | **KEEP high** | <i>aus K</i> marks the input of <i>machen</i>; it does not govern the separate accusative result phrase <i>einen Quotienten …</i>. The following dative is therefore mismatched. Retain the product recast. |
| B24 | <code>src/ch26_03.tex:77–79</code> | **KEEP high** | The copular predicate supplies no dative governor for <i>dem Logarithmus</i>. Retain the product recast. |
| B25 | <code>src/ch27_01.tex:122–124</code> | **KEEP high** | Predicate nominative <i>die Teilchendichte</i> switches to dative <i>der Häufigkeit</i>. Retain the product recast. |
| B26 | <code>src/ch27_01.tex:540–544</code> | **KEEP high** | The factors after the colon are an explanatory apposition; nominative <i>die Wahrscheinlichkeit</i> switches to ungoverned dative <i>der Geschwindigkeit</i>. Retain the proposed <i>als Produkt aus … und …</i> sentence. |
| B27 | <code>src/ch27_02.tex:39–41</code> | **MODIFY replacement, retain high** | The case defect is real, but the original proposal did not explicitly say that the two reactant partition functions are multiplied in the denominator. Use: “Für eine bimolekulare Reaktion in der Gasphase erhält man K‡, indem man die jeweils pro Volumeneinheit genommene Zustandssumme des Komplexes durch **das Produkt** der entsprechenden Zustandssummen der beiden Reaktanten teilt und mit dem Boltzmann-Faktor exp[−Δ‡E₀/(RT)] multipliziert.” |

Result: **26 high groups / 26 sites retained**; **one site dropped**.

## C. Factor-per-step and denominator grouping

| ID | Location | Decision | Adversarial result / final action |
|---|---|---|---|
| C01 | <code>src/ch25_01_practice.tex:73</code> | **KEEP high** | English says “fall by one factor per step,” and the result being proved is a constant adjacent-level ratio. Retain <i>von Schritt zu Schritt wieder jeweils um denselben Faktor abnehmen</i>. |
| C02 | <code>src/ch25_01_solutions.tex:139–140</code> | **KEEP high** | The preceding equality N₁/N₀ = N₂/N₁ establishes the same ratio at each step. Retain the proposed wording with <i>jeweils um denselben Faktor</i>. |
| C03 | <code>src/ch06_03.tex:62–64</code> | **KEEP high** | The formula divides by TΔV. Current spoken syntax can instead mean division by kelvin followed by multiplication. Retain <i>geteilt durch das Produkt aus Kelvin und Kubikmeter pro Mol</i>. |
| C04 | <code>src/ch08_02.tex:237–239</code> | **KEEP high** | The formula divides by RT². Retain <i>geteilt durch das Produkt aus … und K²</i>. |
| C05 | <code>strings/ch22_01.py:54–56</code> | **KEEP high** | Beer–Lambert requires A/(εL), not (A/ε)L. Retain <i>A geteilt durch das Produkt aus Epsilon und L</i>. |

Result: **5 high groups / 5 sites retained**.

## D. Literal figure labels: duplicate audit

| ID | Location | Decision | Adversarial result |
|---|---|---|---|
| D01 | <code>src/ch17_03.tex:102</code> | **DROP duplicate** | Already retained in <code>german_crossbook_microaudit.md</code>, L03, as the first of two occurrences in lines 101–104. |
| D02 | <code>src/ch17_03.tex:103</code> | **DROP duplicate** | Already retained in the same cross-book finding L03. |
| D03 | <code>strings/ch23_01.py:60–61</code> | **DROP duplicate** | Already retained verbatim in <code>german_crossbook_microaudit.md</code>, L02. |
| D04 | <code>src/ch27_01.tex:85–87</code> | **DROP duplicate** | Already retained in <code>german_crossbook_microaudit.md</code>, L05, lines 85–88. |

Result: **0 new groups retained; 4 duplicate sites dropped**.

## E. Other syntax, attachment, and idiom candidates

| ID | Location | Decision | Adversarial result / final action |
|---|---|---|---|
| E01 | <code>src/ch19_03_practice.tex:43–45</code> | **KEEP high** | <i>die beiden Reihenfolgen N₂</i> lacks the required relation, and final <i>sie</i> is ambiguous. Retain the proposed recast with <i>die beiden Reihenfolgen für N₂</i> and <i>lassen sich … unterscheiden</i>. |
| E02 | <code>strings/ch20_01.py:49–50</code> | **KEEP high** | The dative apposition after <i>bei einer Energie</i> does not integrate. Retain <i>treffen sich … auf dem gemeinsamen Energieniveau der beiden nichtbindenden p-Orbitale des Atoms A</i>. |
| E03 | <code>strings/ch23_02.py:64–65</code> | **DROP** | The plural verb <i>führen</i> has a coordinated subject, and sentence-final <i>nach S₀</i> applies to both arrows. The first arrow additionally has the directional modifier <i>nach unten</i>; that does not detach it from the shared destination. The same string was already inspected in the cross-book microaudit’s false-positive discussion. The proposed two-sentence repetition is optional, not a correction. |
| E04 | <code>strings/ch24_03.py:54–56</code> | **DROP** | The nominal opening is a recoverable figure-description fragment, a register used repeatedly in the project’s long descriptions. Adding <i>Die Abbildung zeigt</i> is editorial smoothing, not a high-confidence defect. |
| E05 | <code>src/ch26_02.tex:164–166</code> | **MODIFY replacement and range, retain high** | The original range unnecessarily included the example heading at lines 162–163, and the imperative replacement abandoned the local example register. Use: “Gesucht ist die molare Standardentropie von Argon bei \SI{\val{s262-T}}{\kelvin}; sie soll allein aus seiner molaren Masse, \SI{\val{s262-ar-M}}{\gram\per\mole}, berechnet und mit dem tabellierten Wert $(\val{s262-ar-tab}\pm\val{s262-ar-unc})~\mathrm{J\,K^{-1}\,mol^{-1}}$ verglichen werden.” |
| E06 | <code>strings/ch23_01.py:66</code> | **DROP** | <i>Rauschen der Grundlinie</i> is grammatical, and a curve can be described as “nur noch Rauschen.” <i>Grundlinienrauschen</i> is terser terminology, but the change is taste-only. |
| E07 | <code>backmatter/strings_back.py:147–148</code> | **KEEP high** | <i>die sich zu vergleichen lohnt</i> lacks impersonal <i>es</i> and incorrectly appears reflexive. Retain <i>einige Tabellen stellen Werte nebeneinander, deren Vergleich sich lohnt</i>. |
| E08 | <code>backmatter/strings_back.py:170–173</code> | **MODIFY → medium** | <i>in der Enthalpie unter ihren Elementen liegen</i> is conspicuous translationese, but spatial energy language is still recoverable and not broken grammar. Keep the proposed replacement — <i>Die meisten Verbindungen haben eine niedrigere Enthalpie als ihre Elemente, während freie Atome eine weit höhere Enthalpie aufweisen</i> — as medium-confidence polish, not a high-confidence defect. |

Result: **4 high groups / 4 sites retained**, **1 group/site moved to medium**, and **3 sites dropped**.

## F. Locked terminology and compound spelling

These are project-rule findings rather than matters of personal taste. The termbase locks “straight line” to <i>Gerade</i> and explicitly rejects <i>gerade Linie</i>; <code>stil_de.md:74–77</code> requires ordinary technical compounds to be closed unless a name, formula, or symbol motivates a hyphen.

| ID | Location | Decision | Adversarial result / final action |
|---|---|---|---|
| F01 | <code>strings/ch06_02.py:37–38</code> | **KEEP high** | Retain <i>Zwei nahezu geradlinige Kurven …</i>; it preserves “nearly” without using the forbidden <i>gerade Linien</i>. |
| F02 | <code>strings/ch11_02.py:74–75</code> | **KEEP high** | Retain <i>Die gestrichelte Kurve … verläuft nahe der Achse nahezu geradlinig</i>. |
| F03 | <code>src/ch07_02.tex:379</code> | **KEEP high** | Retain the closed compound <i>Hydrogencarbonationen</i>; the same book already uses it at <code>src/ch08_03_solutions.tex:121</code>. |
| F04 | <code>src/ch11_03.tex:393</code> | **KEEP high** | Retain <i>Cerionen</i>; <i>Cer</i> is an ordinary element name here, not a formula or symbol. |
| F05 | <code>src/ch20_02_practice.tex:25–26</code> | **KEEP high** | Retain <i>Cyclopentadienylanion</i> under the project’s closed-compound rule. |

Result: **5 high groups / 5 sites retained**.

## G. Original medium-confidence item

| ID | Location | Decision | Adversarial result / final action |
|---|---|---|---|
| G01 | <code>src/ch25_01.tex:458–460</code> | **KEEP medium** | <i>mit ihrem Faktor … pro Stufe</i> is compressed but understandable. Retain the proposed <i>deren Besetzungen von Stufe zu Stufe um den Faktor … abnahmen</i> as medium-confidence fluency work. |

Result: **1 medium group / 1 site retained**.

## Final verified queue

### High confidence: 48 groups / 48 sites

- A01–A08: 8 reflexive-verb sites.
- B01–B05 and B07–B27: 26 true product/case sites.
- C01–C05: 5 factor/denominator sites.
- E01, E02, E05, E07: 4 syntax sites.
- F01–F05: 5 locked-style sites.

Of these, B13 and B21 have corrected line ranges; B27 and E05 have corrected replacements. All other retained high findings keep the replacements in the audited report.

### Medium confidence: 2 groups / 2 sites

- E08: <code>backmatter/strings_back.py:170–173</code>, downgraded from high.
- G01: <code>src/ch25_01.tex:458–460</code>, retained at medium.

### Dropped: 8 original high groups / 8 sites

- B06: <code>src/ch01_02.tex:278–279</code> — <i>gleich</i> governs the product phrase.
- D01–D04 — direct cross-book duplicates.
- E03: <code>strings/ch23_02.py:64–65</code> — grammatical shared destination.
- E04: <code>strings/ch24_03.py:54–56</code> — accepted descriptive-fragment register.
- E06: <code>strings/ch23_01.py:66</code> — grammatical wording; compound is optional.

## Coverage and safeguards

- Reopened all 57 original high-confidence source sites and the one original medium site in the current source.
- Compared English only where it established meaning or attachment.
- Checked every candidate path against the consolidated audit, the Chapter 10–18 QA, and the cross-book microaudit.
- Applied the governing-case test individually to all 27 <i>mal</i> candidates; no mechanical “dative after <i>mal</i>” rule was used.
- Did not edit any file under <code>OpenPChemTextbook2026</code>.

## Timing and exposed runtime data

- QA start timestamp (America/New_York): **2026-11-23 21:41:56 -05:00**.
- QA completion timestamp (America/New_York): **2026-11-23 21:49:27 -05:00**.
- Elapsed wall time: **00:07:31**.
- No exact model identifier, reasoning-effort value, or token count was exposed by the runtime, so none is reported.

