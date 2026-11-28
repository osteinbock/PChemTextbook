# German language audit: Chapters 10–18

## Result

Audit of the **current** German source on 2026-11-23. I found **14 actionable items**: **11 errors**, **2 should-fix items**, and **1 suggestion**. The remaining text is notably clean. No high-confidence actionable defect remains in Chapters 12–14 or 17–18, and I found no residual English outside intentional English glosses such as `\engl{...}`.

The pre-existing `checks/ch*/lang_flags.md` and `fixes.md` records were used only as leads. Every item below was rechecked against the current `translations/de/src` file and current 1-based line number; stale/pre-fix wording is not repeated.

## Scope and coverage

All matching files were included: every `ch10_*` through `ch18_*` opener, main section, practice, and solution file. No matching file was skipped.

| Chapter | Files | Physical lines | Coverage |
|---:|---:|---:|---|
| 10 | 16 | 3,686 | opener; 10.1–10.5 main, practice, solutions |
| 11 | 10 | 2,451 | opener; 11.1–11.3 main, practice, solutions |
| 12 | 7 | 1,570 | opener; 12.1–12.2 main, practice, solutions |
| 13 | 13 | 2,826 | opener; 13.1–13.4 main, practice, solutions |
| 14 | 13 | 2,794 | opener; 14.1–14.4 main, practice, solutions |
| 15 | 10 | 2,254 | opener; 15.1–15.3 main, practice, solutions |
| 16 | 10 | 2,098 | opener; 16.1–16.3 main, practice, solutions |
| 17 | 10 | 2,240 | opener; 17.1–17.3 main, practice, solutions |
| 18 | 13 | 2,453 | opener; 18.1–18.4 main, practice, solutions |
| **Total** | **102** | **22,372** | **all requested files** |

English originals under `book/src` were consulted where needed, especially for the two “mol/L Moleküle” constructions below.

## Actionable findings

### Chapter 10

1. **Error — `translations/de/src/ch10_01_practice.tex:8`**
   - German: `Änderungsrateen von $[\mathrm{N_2}]$ und $[\mathrm{H_2}]$`
   - Replace with: `Änderungsraten von $[\mathrm{N_2}]$ und $[\mathrm{H_2}]$`
   - Rationale: Misspelling; the plural of *Änderungsrate* is *Änderungsraten*.

2. **Error — `translations/de/src/ch10_02.tex:301`**
   - German: `vier Mal so oft`
   - Replace with: `viermal so oft`
   - Rationale: The adverbial multiplicative is written as one word in German.

3. **Error — `translations/de/src/ch10_02.tex:334–335`**
   - German: `Die Luft enthält $p/(RT)$ ${}=\SI{\val{s102-no-cair}}{\mole\per\litre}$ Moleküle`
   - Replace with: `Die Stoffmengenkonzentration der Luft beträgt $p/(RT)$ ${}=\SI{\val{s102-no-cair}}{\mole\per\litre}$`
   - Rationale: A value in `mol L^{-1}` is a Stoffmengenkonzentration; the present construction attaches *Moleküle* directly to that unit and is not grammatical German. The English source says “The air holds … mole per litre **of molecules**” (`book/src/ch10_02.tex:325–326`); German needs either *eine Stoffmengenkonzentration von …* or *… mol Moleküle pro Liter*.

4. **Error — `translations/de/src/ch10_02_practice.tex:29–30`**
   - German: `Die Luft enthält \SI{\val{s102-no-cair}}{\mole\per\litre} Moleküle`
   - Replace with: `Die Stoffmengenkonzentration der Luft beträgt \SI{\val{s102-no-cair}}{\mole\per\litre}`
   - Rationale: Same unit/syntax problem as the preceding item. The English has “holds … mole per litre of molecules” (`book/src/ch10_02_practice.tex:25–26`).

5. **Should-fix — `translations/de/src/ch10_03.tex:150–151`**
   - German: `Das ist die Aussage, die Abschnitt~\ref{sec-ch08-shifting} für eine Reaktion in einem einzigen Schritt beiläufig gemacht hat, jetzt hergeleitet.`
   - Replace with: `Damit ist nun die Aussage hergeleitet, die Abschnitt~\ref{sec-ch08-shifting} für eine Reaktion in einem einzigen Schritt beiläufig gemacht hat.`
   - Rationale: The detached *jetzt hergeleitet* has no clean syntactic attachment and reads like translationese; the recast is idiomatic and preserves the meaning.

6. **Should-fix — `translations/de/src/ch10_03.tex:364–365`**
   - German: `In diesem Augenblick beträgt das Technetium-99m den Anteil \val{s103-bmax} des anfänglichen Molybdän-99`
   - Replace with: `In diesem Augenblick beträgt der Anteil des Technetium-99m, bezogen auf die anfängliche Menge an Molybdän-99, \val{s103-bmax}`
   - Rationale: A nuclide itself does not idiomatically *einen Anteil betragen*. The replacement makes the measured share and its comparison basis explicit.

7. **Error — `translations/de/src/ch10_03.tex:420`**
   - German: `deren Änderungsrateen gegebene Funktionen sind`
   - Replace with: `deren Änderungsraten gegebene Funktionen sind`
   - Rationale: Misspelling; plural *Änderungsraten*.

8. **Error — `translations/de/src/ch10_04.tex:431–432`**
   - German: `Über einen weiten Temperaturbereich ist das Arrhenius-Diagramm selbst eines einzelnen Schritts gekrümmt, ihre Aktivierungsenergie ändert sich also mit der Temperatur.`
   - Replace with: `Über einen weiten Temperaturbereich ist das Arrhenius-Diagramm selbst eines einzelnen Schritts gekrümmt, die Aktivierungsenergie dieses Schritts ändert sich also mit der Temperatur.`
   - Rationale: Feminine *ihre* has no viable antecedent: *Diagramm* is neuter and *Schritt* masculine. Naming the intended possessor removes the agreement/attachment error.

9. **Suggestion — `translations/de/src/ch10_05.tex:252–253`**
   - German: `Ziehen der Wurzel auf beiden Seiten ergibt mit $(ab)^{1/2}=a^{1/2}b^{1/2}$ die Beziehung`
   - Replace with: `Ziehen wir auf beiden Seiten die Wurzel, so ergibt sich mit $(ab)^{1/2}=a^{1/2}b^{1/2}$ die Beziehung`
   - Rationale: *Ziehen der Wurzel auf beiden Seiten* is stiff nominal translationese; the active mathematical instruction is more idiomatic.

### Chapter 11

10. **Error — `translations/de/src/ch11_03.tex:310`**
    - German: `Änderungsrateen mal die Schrittweite`
    - Replace with: `Änderungsraten mal die Schrittweite`
    - Rationale: Misspelling; plural *Änderungsraten*.

11. **Error — `translations/de/src/ch11_03.tex:312`**
    - German: `die Änderungsrateen sind mit den Werten derselben Zeile ausgewertet`
    - Replace with: `die Änderungsraten sind mit den Werten derselben Zeile ausgewertet`
    - Rationale: Misspelling; plural *Änderungsraten*.

12. **Error — `translations/de/src/ch11_03_solutions.tex:54`**
    - German: `Zu Beginn betragen die Änderungsrateen`
    - Replace with: `Zu Beginn betragen die Änderungsraten`
    - Rationale: Misspelling; plural *Änderungsraten*.

### Chapter 15

13. **Error — `translations/de/src/ch15_01.tex:111`**
    - German: `die Niveaus vier Mal so weit auseinanderliegen`
    - Replace with: `die Niveaus viermal so weit auseinanderliegen`
    - Rationale: The adverbial multiplicative is written as one word.

### Chapter 16

14. **Error — `translations/de/src/ch16_01.tex:68`**
    - German: `in doppeltem Abstand trägt vier Mal so viel bei`
    - Replace with: `in doppeltem Abstand trägt viermal so viel bei`
    - Rationale: The adverbial multiplicative is written as one word.

## Recurring patterns

- **Accidental double vowel in a plural:** `Änderungsrateen` occurs five times across Chapters 10 and 11. All five should become `Änderungsraten`.
- **Separated multiplicative adverb:** `vier Mal` occurs three times across Chapters 10, 15, and 16. In all three contexts the correct spelling is `viermal`.
- **Quantity/unit phrasing:** two related Chapter 10 passages render “mole per litre of molecules” as `mol/L Moleküle`. Recasting the value explicitly as a *Stoffmengenkonzentration* fixes both grammar and terminology.
- The remaining two substantive items are isolated attachment problems: the detached participle in `ch10_03.tex` and the antecedentless possessive in `ch10_04.tex`.

## Acceptable choices deliberately not flagged

- Intentional English glosses inside `\engl{...}` are not residual untranslated prose.
- Established book terminology such as *freie Enthalpie*, *Arrhenius-Diagramm*, *doppelt-logarithmisches Diagramm*, *lineare Auftragung*, and the reflexive physics usage *sich mischen* is internally consistent in the current source.
- `translations/de/src/ch17_01.tex:235–240` — `Die Rydberg-Konstante [displayed definition] ist eine Wellenzahl` — is normal mathematical prose: the display functions as the definition inserted between subject and predicate. No edit is warranted.
- Formula symbols, isotope names, English technical glosses, and standard abbreviations were not treated as residual English.

## Overall assessment

The current translation is fluent and terminologically disciplined after the earlier correction pass. The remaining defects are mostly mechanical and can be repaired safely with local substitutions. The two Chapter 10 recasts marked *should-fix* improve genuinely awkward syntax; the final item is optional polish.
