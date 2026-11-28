# German language audit: chapters 00–09

## Scope and method

- Audited the **current** German source under `translations/de/src`, covering every one of the **127** matching `ch00_*` through `ch09_*` files: 10 openers, 43 main-section files, 37 practice files, and 37 solution files (**24,641 source lines** in total).
- Compared the matching English files under `book/src` wherever the source wording was needed to establish a calque or mistranslation.
- Checked current wording and 1-based line numbers directly in the present source. Stale findings from the 2026-11-22 `lang_flags.md` files that have already been fixed are not repeated.
- This is a language audit, not a science review. The list below is deliberately high-confidence; purely optional rewrites have been omitted.

## Actionable findings

### Errors (6)

1. **`src/ch04_01_solutions.tex:4–5`**
   - German now: `Jede Art, die Tintenmoleküle zwischen den Wassermolekülen unterzubringen, ist ein Mikrozustand, und da sich die Energie kaum ändert, sind sie etwa gleich wahrscheinlich.`
   - Replace with: `Jede Art, die Tintenmoleküle zwischen den Wassermolekülen unterzubringen, ist ein Mikrozustand; da sich die Energie kaum ändert, sind diese Mikrozustände etwa gleich wahrscheinlich.`
   - Rationale: The plural pronoun `sie` has no grammatically matching explicit antecedent for the intended meaning; its nearest plural antecedent is `Tintenmoleküle`, although the things that are equally probable are the microstates. English source, `book/src/ch04_01_solutions.tex:4–5`: “Each way ... is a microstate, and ... they are about equally probable.”

2. **`src/ch07_02.tex:101`**
   - German now: `Eine positive Zahl mal einer negativen ist negativ, also ist jeder Term ...`
   - Replace with: `Das Produkt aus einer positiven und einer negativen Zahl ist negativ, also ist jeder Term ...`
   - Rationale: `mal einer negativen` is malformed in this construction. The replacement is idiomatic mathematical German and removes the case problem. English source, `book/src/ch07_02.tex:97`: “A positive number times a negative one is negative ...”

3. **`src/ch07_02.tex:157–158`**
   - German now: `Ein Mol Luft in seine reinen Komponenten zu zerlegen kostet mindestens ... , gleich mit welcher Maschine.`
   - Replace with: `Ein Mol Luft in seine reinen Komponenten zu zerlegen kostet mindestens ... , ganz gleich, welche Maschine eingesetzt wird.`
   - Rationale: `gleich mit welcher Maschine` is not a complete idiomatic equivalent of “regardless of which machine.” English source, `book/src/ch07_02.tex:149–150`: “... costs at least ..., whatever the machine.”

4. **`src/ch09_02.tex:78–79`**
   - German now: `die \val{s92-k-diff}~mV Unterschied sind die Streuung zwischen zwei Datensammlungen.`
   - Replace with: `der Unterschied von \val{s92-k-diff}~mV entspricht der Streuung zwischen zwei Datensammlungen.`
   - Rationale: Singular `Unterschied` conflicts with plural article and verb (`die ... sind`). English source, `book/src/ch09_02.tex:73`: “the ... mV between them is the spread between two compilations.”

5. **`src/ch09_02.tex:427`**
   - German now: `Änderung der der freien Reaktionsenthalpie.`
   - Replace with: `Änderung der freien Reaktionsenthalpie.`
   - Rationale: Accidental duplicate article. English source, `book/src/ch09_02.tex:406–407`: “the change follows that of the reaction Gibbs energy.”

6. **`src/ch09_03.tex:50–51`**
   - German now: `... ein Satz von Zellen, die in Reihe geschaltet sind, der Pluspol jeder Zelle mit dem Minuspol der nächsten verbunden.`
   - Replace with: `... ein Satz von Zellen, die in Reihe geschaltet sind, wobei der Pluspol jeder Zelle mit dem Minuspol der nächsten verbunden ist.`
   - Rationale: The English absolute construction was carried over without a finite German predicate. English source, `book/src/ch09_03.tex:44–45`: “..., the positive terminal of each joined to the negative terminal of the next.”

### Should-fix (9)

1. **`src/ch00_01.tex:203–204`**
   - German now: `... die Einheit \(\mathrm{kcal^2\,kJ^{-1}}\), die keine Energie hat.`
   - Replace with: `... die Einheit \(\mathrm{kcal^2\,kJ^{-1}}\), die keine Energieeinheit ist.`
   - Rationale: A unit does not “have energy”; it is or is not an energy unit. This is an overly literal rendering of `book/src/ch00_01.tex:194`: “which no energy carries.”

2. **`src/ch03_01_solutions.tex:20`**
   - German now: `Die Gleichung verbrennt zwei Mol Wasserstoff, also ist ...`
   - Replace with: `Nach der Gleichung verbrennen zwei Mol Wasserstoff, also ist ...`
   - Rationale: A chemical equation does not itself burn a substance; the English shorthand was translated too literally. English source, `book/src/ch03_01_solutions.tex:19`: “The equation burns two moles of hydrogen ...”

3. **`src/ch07_01.tex:106`**
   - German now: `Gegen \(x_\mathrm{B}\) aufgetragen, hängt das molare Volumen von Ethanol und Wasser unter die Gerade durch, die ...`
   - Replace with: `Gegen \(x_\mathrm{B}\) aufgetragen, liegt das molare Volumen von Ethanol und Wasser unter der Geraden, die ...`
   - Rationale: `unter die Gerade durchhängen` is awkward and case-unstable here; the proposed wording states the plotted relation directly. English source, `book/src/ch07_01.tex:104`: “the molar volume of ethanol and water sags below the straight line ...”

4. **`src/ch08_01.tex:19–20`**
   - German now: `Die Gleichgewichtszusammensetzung jedes Gemischs derselben Stoffe bei derselben Temperatur genügt dieser einen reinen Zahl.`
   - Replace with: `Die Gleichgewichtszusammensetzung jedes Gemischs derselben Stoffe bei derselben Temperatur wird durch dieselbe dimensionslose Zahl bestimmt.`
   - Rationale: In German, a value can satisfy an equation or condition, but a composition does not `einer Zahl genügen`. English source, `book/src/ch08_01.tex:18–19`: “The equilibrium composition ... satisfies this one pure number.”

5. **`src/ch08_02_practice.tex:47–48`**
   - German now: `... bei konstanten anderen beiden Stoffmengen ...`
   - Replace with: `... wenn die beiden anderen Stoffmengen konstant gehalten werden ...`
   - Rationale: The adjective/determiner order in `konstanten anderen beiden` is unidiomatic and obscures which quantities are held constant. English source, `book/src/ch08_02_practice.tex:43`: “with the other two amounts held constant.”

6. **`src/ch08_03.tex:309–310`**
   - German now: `In reinem Wasser sind die gelösten Ionen so wenige, dass \(\gamma_\pm\approx1\) ist ...`
   - Replace with: `In reinem Wasser ist die Zahl der gelösten Ionen so gering, dass \(\gamma_\pm\approx1\) ist ...`
   - Rationale: `die Ionen sind so wenige` is a conspicuous English-shaped construction in formal German. English source, `book/src/ch08_03.tex:289–290`: “the dissolved ions are so few that ...”

7. **`src/ch08_04.tex:425`**
   - German now: `Sie reichern sich im Kreislauf an und kosten Ausbeute ...`
   - Replace with: `Sie reichern sich im Kreislauf an und mindern die Ausbeute ...`
   - Rationale: `Ausbeute kosten` is a direct calque and is not idiomatic German in this sense. English source, `book/src/ch08_04.tex:391–392`: “They build up in the loop and cost yield ...”

8. **`src/ch09_01.tex:383–384`**
   - German now: `Ihre Enthalpie steigt stärker, um \(\Delta_\mathrm{r}H^\circ=...\)`
   - Replace with: `Ihre Enthalpie steigt um einen größeren Betrag, nämlich um \(\Delta_\mathrm{r}H^\circ=...\)`
   - Rationale: `steigt stärker, um` does not idiomatically express a larger numerical increase. English source, `book/src/ch09_01.tex:372–373`: “Their enthalpy rises by more, ...”

9. **`src/ch09_03_practice.tex:44–45`**
   - German now: `Bei einer Hyperkaliämie steigt die Konzentration der Kaliumionen im Blut über ihren Normalbereich.`
   - Replace with: `Bei einer Hyperkaliämie steigt die Konzentration der Kaliumionen im Blut über den Normalbereich hinaus.`
   - Rationale: Standard German requires `über ... hinaus` for exceeding a range; the current wording follows English too closely. English source, `book/src/ch09_03_practice.tex:35–36`: “... rises above its normal range.”

## Recurring patterns

- The remaining issues are sparse. The clearest recurring pattern is literal transfer of compact English prose into German (`eine Gleichung verbrennt`, `einer Zahl genügen`, `Ausbeute kosten`, English absolute construction).
- A smaller group consists of local agreement, case, or function-word slips (`die ... Unterschied sind`, `der der`, `mal einer negativen`, missing `hinaus`).
- No unintended residual English prose was found. English in the historical quotation in `ch04_03.tex`, source comments/macros, and explicitly English labels is intentional.

## Deliberate or acceptable choices not flagged

- The displayed equation in **`src/ch05_04.tex:108–113`** belongs syntactically to the surrounding sentence: the predicate `ist der Fugazitätskoeffizient` after the display is normal mathematical German and is not a fluency defect.
- Grammatically valid ellipses such as `der der ...` elsewhere were not reported merely because they are visually repetitive; only the accidental duplicate article at `ch09_02.tex:427` is an error.
- Established project choices—including `Peak/Peakfläche`, `Exzesswärmekapazität`, `Umschlagtemperatur`, `Fluchttendenz`, `scheinbare Gleichgewichtskonstante`, substance-name subscripts, and deliberately retained English labels—were treated as termbase/editorial decisions, not defects.
- Equation punctuation and lower-case sentence continuation after displays were accepted where the equation is grammatically integrated into the sentence.

## Totals

- **15 actionable findings:** 6 errors and 9 should-fix items.
- **0 optional style-only suggestions** listed, by design.
