# Cross-book German micro-audit

Audited roots (read-only):

- `translations\de\src`
- `translations\de\strings`
- `translations\de\backmatter`

Deduplication references:

- `review-workspace/OpenPChem_German_Language_Audit_for_Claude_2026-11-23.md`
- `review-workspace/german_deep_QA_ch10_18.md` (retained queue only)

## Result

The four requested pattern families were searched across all current German TeX and Python string/backmatter files. After contextual review and exact-location deduplication, this report retains:

| Family | New finding groups | Concrete occurrences |
|---|---:|---:|
| Standalone `einhalb` | 4 | 4 |
| Literal labels around `beschriftet` | 5 | 10 |
| Calqued `liest sich` | 2 | 2 |
| Clear `weder ... noch` agreement errors | 0 | 0 |
| **Total** | **11** | **16** |

All retained items are high-confidence language edits. No source file was changed.

## I. Standalone `einhalb`

Valid compounds such as `zweieinhalb` were excluded lexically. In the remaining current sites, mathematical notation is the safest replacement; it avoids treating English “one half” as a German standalone numeral.

### E01 — `src/ch08_03.tex:243–245`

- **Current:** `Die gepunkteten Linien markieren den p$K_\mathrm{a}$-Wert und den Anteil einhalb; das schattierte Band, eine pH-Einheit beiderseits des p$K_\mathrm{a}$-Werts, ist der Pufferbereich.`
- **Replace with:** `Die gepunkteten Linien markieren den p$K_\mathrm{a}$-Wert und den Anteil $1/2$; das schattierte Band, eine pH-Einheit beiderseits des p$K_\mathrm{a}$-Werts, ist der Pufferbereich.`
- **Reason:** Standalone `einhalb` is nonstandard/marked here. English has “a fraction of one half”; `$1/2$` preserves the exact value without an English-shaped number word.
- **Confidence:** high.

### E02 — `src/ch25_03.tex:403–404`

- **Current:** `Wasserstoff, dessen Kerne Protonen mit dem Spin einhalb sind, zeigt am deutlichsten, wofür die Symmetriezahl steht.`
- **Replace with:** `Wasserstoff, dessen Kerne Protonen mit dem Spin $1/2$ sind, zeigt am deutlichsten, wofür die Symmetriezahl steht.`
- **Reason:** German physics prose conventionally writes the spin quantum number as `$1/2$`; `einhalb` directly copies English “spin one half”.
- **Confidence:** high.

### E03 — `src/ch25_03_solutions.tex:110–112`

- **Current:** `Protonen haben den Spin einhalb, und ihre Gesamtwellenfunktion wechselt bei Vertauschung das Vorzeichen, also nehmen die geraden Niveaus die antisymmetrischen Spinzustände, die in der Minderzahl sind.`
- **Replace with:** `Protonen haben den Spin $1/2$, und ihre Gesamtwellenfunktion wechselt bei Vertauschung das Vorzeichen, also nehmen die geraden Niveaus die antisymmetrischen Spinzustände, die in der Minderzahl sind.`
- **Reason:** Same standalone-number calque as E02.
- **Confidence:** high.

### E04 — `src/ch25_04_solutions.tex:59–61`

- **Current:** `Ein nichtlinearer Rotor hat $q_\mathrm{R}\propto T^{3/2}$, also ist $n=\frac{3}{2}$, je einhalb für jede seiner drei Rotationsachsen.`
- **Replace with:** `Ein nichtlinearer Rotor hat $q_\mathrm{R}\propto T^{3/2}$, also ist $n=\frac{3}{2}$, je $1/2$ für jede seiner drei Rotationsachsen.`
- **Reason:** Standalone `einhalb` is nonstandard/marked; the surrounding sentence already uses mathematical fractions.
- **Confidence:** high.

### Deduplicated and false-positive family members

- `strings/ch08_03.py:41–42` contains two standalone occurrences already reported as consolidated finding S08-01; they are not repeated here.
- `src/ch10_05_solutions.tex:117` is retained as H11 in `german_deep_QA_ch10_18.md`; it is not repeated here.
- Compounds such as `zweieinhalb` are legitimate German number words and were not treated as matches.

## II. Literal labels around `beschriftet`

Quotation marks are required below because the following words reproduce literal figure text and otherwise either fail to form a noun phrase after `mit` or acquire the wrong case. By contrast, symbolic/numeric labels and syntactically integrated descriptions such as `mit seiner Fläche beschriftet` do not automatically need quotation marks.

### L01 — `strings/ch02_01.py:23–27` (four occurrences)

- **Current:** `Der obere zeigt in das System und ist mit Wärme hinein, q > #0, beschriftet; der untere zeigt heraus und ist mit Wärme heraus, q < #1, beschriftet. Rechts stehen zwei gerade Pfeile für Arbeit. Der obere zeigt in das System und ist mit am System verrichtete Arbeit, w > #2, beschriftet; der untere zeigt heraus und ist mit vom System verrichtete Arbeit, w < #3, beschriftet.`
- **Replace with:** `Der obere zeigt in das System und ist mit „Wärme hinein, q > #0“ beschriftet; der untere zeigt heraus und ist mit „Wärme heraus, q < #1“ beschriftet. Rechts stehen zwei gerade Pfeile für Arbeit. Der obere zeigt in das System und ist mit „am System verrichtete Arbeit, w > #2“ beschriftet; der untere zeigt heraus und ist mit „vom System verrichtete Arbeit, w < #3“ beschriftet.`
- **Reason:** These are four literal strings printed on the arrows. Without quotation marks, especially `mit am System verrichtete Arbeit`, the label retains nominative/accusative morphology after `mit` and is syntactically malformed.
- **Confidence:** high.

### L02 — `strings/ch23_01.py:59–62`

- **Current:** `Die waagerechte Achse ist die Wellenlänge von #0 bis #1 nm; der Bereich ab #2 nm ist schattiert und mit sichtbar beschriftet.`
- **Replace with:** `Die waagerechte Achse ist die Wellenlänge von #0 bis #1 nm; der Bereich ab #2 nm ist schattiert und mit „sichtbar“ beschriftet.`
- **Reason:** `sichtbar` is the literal label. Bare `mit sichtbar` has no grammatical nominal complement.
- **Confidence:** high.

### L03 — `src/ch17_03.tex:101–104` (two occurrences)

- **Current:** `Teilbild a, beschriftet mit erwartet, zeigt ein durchgehendes linsenförmiges Band, überall gefüllt und in der Mitte am breitesten. Teilbild b, beschriftet mit beobachtet, zeigt nur die beiden gekrümmten Ränder einer solchen Linse, zwei getrennte Spuren, die sich an ihren Enden treffen, mit nichts dazwischen.`
- **Replace with:** `Teilbild a, mit „erwartet“ beschriftet, zeigt ein durchgehendes linsenförmiges Band, überall gefüllt und in der Mitte am breitesten. Teilbild b, mit „beobachtet“ beschriftet, zeigt nur die beiden gekrümmten Ränder einer solchen Linse, zwei getrennte Spuren, die sich an ihren Enden treffen, mit nichts dazwischen.`
- **Reason:** `erwartet` and `beobachtet` reproduce the two literal panel labels. Without quotation marks, neither participle is a valid complement of `mit` in this construction.
- **Confidence:** high.

### L04 — `src/ch23_03.tex:104` (two occurrences)

- **Current:** `Das Pumpen ist ein dünner durchgezogener Pfeil mit offener Spitze, ein schneller Schritt ein gewellter Pfeil mit der Beschriftung schnell und der Laserübergang ein dicker gerader Pfeil mit der Beschriftung Laser, langsam.`
- **Replace with:** `Das Pumpen ist ein dünner durchgezogener Pfeil mit offener Spitze, ein schneller Schritt ein gewellter Pfeil mit der Beschriftung „schnell“ und der Laserübergang ein dicker gerader Pfeil mit der Beschriftung „Laser, langsam“.`
- **Reason:** Both phrases name literal text printed in the diagram. Quotation marks delimit the label, especially the comma-containing `Laser, langsam`.
- **Confidence:** high.

### L05 — `src/ch27_01.tex:85–88`

- **Current:** `Eine durchgezogene Kurve beginnt links flach, wo die Reaktanten A und B getrennt sind, steigt zu einem einzigen glatten Maximum an und fällt rechts auf einen tieferen Boden ab, der mit Produkte beschriftet ist.`
- **Replace with:** `Eine durchgezogene Kurve beginnt links flach, wo die Reaktanten A und B getrennt sind, steigt zu einem einzigen glatten Maximum an und fällt rechts auf einen tieferen Boden ab, der mit „Produkte“ beschriftet ist.`
- **Reason:** `Produkte` is the exact label. Without quotation marks, `mit` would require dative plural `Produkten`; quoting correctly preserves the printed nominative form.
- **Confidence:** high.

### Deduplicated and false-positive family members

- Already consolidated and therefore omitted: `strings/ch13_04.py:58–64` (`einfallende Welle`, `gebeugte Welle`, `direkter Strahl`) and `strings/ch16_01.py:34` (`konstant`).
- Already correct because literal labels are quoted: `strings/ch06_01.py:94–95,106–108`, `src/ch09_03.tex:151–156`, and `src/ch23_03.tex:109` (`„langsam“`).
- Correct descriptive complements, not literal-label case errors, include `strings/ch00_02.py:91` (`mit ihrem Inhalt beschriftet`), `strings/ch02_01.py:20–21` (`mit seiner inneren Energie ...`), `src/ch03_01.tex:159` (`mit seiner Umwandlung`), and `strings/ch14_03.py:45` (`mit seiner Fläche samt Vorzeichen`).
- Symbolic or numeric labels do not require quotation marks merely because `beschriftet` is used: examples include `strings/ch13_04.py:49,65,71`, `strings/ch17_03.py:77–79`, `strings/ch24_01.py:54–56`, `src/ch16_02.tex:84–86`, `src/ch21_01.tex:76`, and `src/ch24_01.tex:180`.
- Bare category nouns with grammatically possible zero articles are not clear errors: `src/ch06_01.tex:75` (`mit Eis beschriftete Bereich`) and `strings/ch23_02.py:54–65` (`mit Absorption/Fluoreszenz/Phosphoreszenz beschriftet`). Quotation marks would be editorially possible but are not required for grammaticality.

## III. Calqued `liest sich`

All three current exact matches were reviewed. One is already consolidated; the other two are retained.

### R01 — `src/ch09_01.tex:57–60`

- **Current:** `Das Zellschema, Zn(s) | Zn²⁺(aq) ‖ Cu²⁺(aq) | Cu(s), liest sich so: Zinkmetall in Kontakt mit Zinkionen in wässriger Lösung, eine Salzbrücke, dann Kupferionen in wässriger Lösung in Kontakt mit Kupfermetall.`
- **Replace with:** `Das Zellschema, Zn(s) | Zn²⁺(aq) ‖ Cu²⁺(aq) | Cu(s), wird so gelesen: Zinkmetall in Kontakt mit Zinkionen in wässriger Lösung, eine Salzbrücke, dann Kupferionen in wässriger Lösung in Kontakt mit Kupfermetall.`
- **Reason:** For decoding notation, English “reads” is idiomatically passive in German (`wird gelesen`); reflexive `liest sich` is a calque.
- **Confidence:** high.

### R02 — `src/ch17_03.tex:320–322`

- **Current:** `Mit dem vorangestellten Orbital bezeichnet 3p\,${}^{2}\mathrm{P}_{3/2}$ das obere Niveau einer der Natriumlinien, und 3d\,${}^{2}\mathrm{D}_{5/2}$ liest sich als ein d-Elektron der dritten Schale in einem Niveau mit $j=\tfrac{5}{2}$ und sechs Zuständen.`
- **Replace with:** `Mit dem vorangestellten Orbital bezeichnet 3p\,${}^{2}\mathrm{P}_{3/2}$ das obere Niveau einer der Natriumlinien, und 3d\,${}^{2}\mathrm{D}_{5/2}$ steht für ein d-Elektron der dritten Schale in einem Niveau mit $j=\tfrac{5}{2}$ und sechs Zuständen.`
- **Reason:** `liest sich als` directly mirrors English “reads as”. `steht für` preserves the notation-to-meaning relation without changing the science.
- **Confidence:** high.

### Deduplicated family member

- `backmatter/strings_back.py:15` (`Jede Zeile liest sich als Gleichung`) is already consolidated finding BM-01 and is omitted.

## IV. Subject–verb agreement with `weder ... noch`

**No clear new agreement error was found.**

The apparent singular cases all coordinate two singular alternatives. Singular agreement is acceptable in this construction, particularly when the verb follows the nearer singular member; therefore these do not meet the requested “clear error” threshold:

- `src/ch02_01_solutions.tex:6` — `weder ein Strom noch ein Rührer führt ...`
- `src/ch04_03.tex:455` — `Weder der erste noch der zweite Hauptsatz wird verletzt.`
- `src/ch06_01.tex:40` — `weder eine Flüssigkeit noch ein Gas beteiligt ist`
- `src/ch15_01.tex:61` — `weder eine Welle noch ein Teilchen übrig [bliebe]`
- `src/ch15_02.tex:522` — `Weder die Höhe noch die Breite ... ist direkt gemessen worden`
- `src/ch18_04_solutions.tex:117` — `Weder ... noch ... kann sich ... mischen`
- `src/ch27_02.tex:315` — `Weder das Massenmodell noch die Wahl ... ändert ...`

Where a coordinated member is plural, the current text already uses plural agreement, for example `src/ch04_03.tex:236–237`, `src/ch22_04.tex:394–395`, and `src/ch23_01.tex:19–20`.

Other search hits such as `src/ch06_04.tex:226` and `src/ch21_03.tex:93` concern punctuation or parallel-clause structure, not subject–verb agreement, and were outside this micro-audit's retained scope.

## Completion metadata

- Completion timestamp (local): **2026-11-23 21:34:54 -05:00**.
- Exact runtime/model identifier: **not exposed**.
- Reasoning-effort setting: **not exposed**.
- Token counts: **not exposed**.
- Elapsed runtime: **not exposed and not estimated**.
