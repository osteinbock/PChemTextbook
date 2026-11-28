# German string-value audit, chapters 10–18

## Scope

Audited the current user-visible German values in all 31 chapter string modules from `translations/de/strings/ch10_01.py` through `ch18_04.py` (2,358 physical source lines): `FIG`, `CSV`, `VALUES`, and nonempty `TIKZ` replacement values. English lookup keys, comments, identifiers, and empty extraction scaffolds were excluded. Findings below were rechecked against the current files on 2026-11-23. No suggestion-level or taste-only edits are included.

**Count:** 13 findings: 7 errors and 6 should-fix items.

## Findings

1. **Should-fix** — `translations/de/strings/ch10_02.py:46–47`
   - Current: `Konzentration und Logarithmus sind gegen die Zeit gekrümmt, ihr Kehrwert ist eine Gerade.`
   - Replace with: `Konzentration und Logarithmus sind gegen die Zeit gekrümmt; der Kehrwert der Konzentration ist eine Gerade.`
   - Reason: `ihr` can refer to the coordinated plural (“their reciprocal”) or to `Konzentration`; the intended third plot is specifically the reciprocal of the concentration. Naming it removes a real antecedent ambiguity.

2. **Error** — `translations/de/strings/ch10_03.py:27`
   - Current: `Anteil beta, aus reinem alpha`
   - Replace with: `Anteil in der β-Form, aus reiner α-Lactose`
   - Reason: Lowercase English `alpha`/`beta` remains in a German CSV heading. The replacement also matches the terminology already used in this module's figure label and description.

3. **Error** — `translations/de/strings/ch10_03.py:28`
   - Current: `Anteil beta, aus reinem beta`
   - Replace with: `Anteil in der β-Form, aus reiner β-Lactose`
   - Reason: Same residual-English/inconsistent-terminology defect as line 27.

4. **Should-fix** — `translations/de/strings/ch12_02.py:38–39`
   - Current: `Von #0 bis #1 s wird die Glocke pro zehnfacher Zeit etwa dreimal so breit, ihr Maximum fällt.`
   - Replace with: `Von #0 bis #1 s wird die Glocke mit jeder Verzehnfachung der Zeit etwa dreimal so breit; ihr Maximum sinkt.`
   - Reason: `pro zehnfacher Zeit` is not idiomatic German. `Mit jeder Verzehnfachung der Zeit` states the factor-of-ten relation naturally; the semicolon also repairs the comma splice.

5. **Should-fix** — `translations/de/strings/ch12_02.py:51–52`
   - Current: `Diffusionszeit gegen Strecke, doppelt-logarithmisch: Geraden der Steigung #0; eine Synapse dauert unter einer Mikrosekunde, ein Zentimeter Wasser Stunden.`
   - Replace with: `Diffusionszeit gegen Strecke, doppelt-logarithmisch: Geraden der Steigung #0; Glutamat diffundiert in weniger als einer Mikrosekunde durch den synaptischen Spalt, Sauerstoff in mehreren Stunden durch einen Zentimeter Wasser.`
   - Reason: A synapse does not itself “last” for a diffusion time, and `ein Zentimeter Wasser Stunden` is an overly compressed, nonidiomatic ellipsis. The replacement names the processes shown by the two plotted curves.

6. **Error** — `translations/de/strings/ch13_04.py:19`
   - Current: `beide Spalte offen`
   - Replace with: `beide Spalten offen`
   - Reason: Plural agreement: `beide` requires plural `Spalten`.

7. **Error** — `translations/de/strings/ch13_04.py:29`
   - Current: `Elektronen, beide Spalte offen (berechneter Durchlauf)`
   - Replace with: `Elektronen, beide Spalten offen (berechneter Durchlauf)`
   - Reason: Same plural-agreement error as line 19.

8. **Error** — `translations/de/strings/ch13_04.py:58–64`
   - Current snippets: `beschriftet mit einfallende Welle`; `beschriftet mit gebeugte Welle`; `mit direkter Strahl beschriftet`
   - Replace with: `mit „einfallende Welle“ beschriftet`; `mit „gebeugte Welle“ beschriftet`; `mit „direkter Strahl“ beschriftet`
   - Reason: These are literal nominative label texts. Without quotation marks, their uninflected nominative forms clash grammatically with dative `mit`. Quotation marks also follow `stil_de.md` for quoted wording.

9. **Should-fix** — `translations/de/strings/ch16_01.py:34`
   - Current: `beschriftet mit konstant`
   - Replace with: `mit „konstant“ beschriftet`
   - Reason: `konstant` is the literal text printed in the figure, not a free adverbial complement. Quoting the label makes the construction grammatical and follows the style guide's quotation convention.

10. **Should-fix** — `translations/de/strings/ch17_02.py:54–55`
    - Current: `in Einheiten von eins durch pi mal den Bohrschen Radius hoch drei`
    - Replace with: `in Einheiten von eins geteilt durch das Produkt aus pi und dem Bohrschen Radius hoch drei`
    - Reason: The current spoken-math wording can be parsed as `(1/π) × a₀³`; the intended unit is `1/(πa₀³)`. The replacement makes the denominator's scope unambiguous.

11. **Error** — `translations/de/strings/ch17_03.py:58–59`
    - Current: `3p des Natriums spaltet in zwei Niveaus im Abstand von #0 reziproken Zentimetern auf`
    - Replace with: `Das 3p-Niveau des Natriums spaltet sich in zwei Niveaus im Abstand von #0 reziproken Zentimetern auf`
    - Reason: In this intransitive sense, `aufspalten` is reflexive (`sich in … aufspalten`). The current sentence is missing `sich`; adding `Niveau` also supplies a natural nominal head.

12. **Should-fix** — `translations/de/strings/ch18_03.py:65`
    - Current: `die senkrechte Achse zeigt die erste Ionisierungsenergie von #2 bis #3 eV, gemessen außer dem berechneten Wert des Wasserstoffs.`
    - Replace with: `die senkrechte Achse zeigt die erste Ionisierungsenergie von #2 bis #3 eV; alle Werte sind gemessen, mit Ausnahme des berechneten Werts für Wasserstoff.`
    - Reason: `gemessen außer dem berechneten Wert` is a dangling, translation-like modifier. The replacement states the exception with a clear subject and idiomatic construction.

13. **Error** — `translations/de/strings/ch18_04.py:46`
    - Current: `Die Konfiguration 2s² 2p² spaltet in die Terme ³P, ¹D und ¹S auf, ³P in drei eng benachbarte Niveaus.`
    - Replace with: `Die Konfiguration 2s² 2p² spaltet sich in die Terme ³P, ¹D und ¹S auf, der Term ³P wiederum in drei eng benachbarte Niveaus.`
    - Reason: `aufspalten` again requires the reflexive pronoun when the configuration is the thing that splits. Supplying `der Term` also removes the overly abrupt second ellipsis.

## Recurring patterns and accepted choices

- Literal prose labels were left unquoted in two accessibility descriptions (`ch13_04`, `ch16_01`), producing case/syntax problems; mathematical labels such as `Δs = d sin θ` do not have this problem.
- Two occurrences of nonreflexive `aufspalten` remain (`ch17_03`, `ch18_04`).
- The locked or deliberate forms in the current files—including `freie Enthalpie`, `potentielle Energie`, `Wahrscheinlichkeitsdichte`, `m Index l` in spoken accessibility text, and Germanized element/name spellings—were treated as acceptable and not reported.
