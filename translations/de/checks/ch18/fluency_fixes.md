# Fluency fixes, Chapter 18 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences in
  `translations/de/agents/fluency_run_brief.md`, step 2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch18/fluency_flags.md` (F1–F102: 36 should-fix, 66 suggestions; none for OS)
- Method: a Python script parsed the flag file and replaced each **Now** with its **Proposed** text, in flag order,
  reporting applied / already applied / not found. All 102 **Now** texts were found exactly once. A second script
  confirmed that every **Proposed** keeps the same `\val`, `\SI`, `\ref`, `\eqref`, `\label` and `\term` macros, the
  same digits and the same brace balance as its **Now**. Each flag was read in context; the restructured sentences
  were checked against `book/src/ch18_*.tex`.
- Uncommitted edit by another agent kept: `ch18_04_practice.tex` "Abzählregel" (in place of "Multiplikationsregel").

## Applied

All flags except F28, each exactly as written:

- Should-fix (36): F4, F7, F8, F11, F12, F14, F16, F17, F18, F20, F23, F24, F26, F27, F29, F30, F32, F36, F40, F43,
  F44, F46, F51, F52, F54, F57, F58, F60, F67, F71, F73, F79, F86, F88, F95, F96.
- Suggestions (65): F1, F2, F3, F5, F6, F9, F10, F13, F15, F19, F21, F22, F25, F31, F33, F34, F35, F37, F38, F39,
  F41, F42, F45, F47, F48, F49, F50, F53, F55, F56, F59, F61, F62, F63, F64, F65, F66, F68, F69, F70, F72, F74, F75,
  F76, F77, F78, F80, F81, F82, F83, F84, F85, F87, F89, F90, F91, F92, F93, F94, F97, F98, F99, F100, F101, F102.

Notes from the context check: F91 moves the section reference from the antisymmetric wavefunction to "Austausch";
both are in Section 18.3 (`\term{Austausch}` is defined there), so the pointer stays correct. F33 keeps the current
German "mit $x$ anstelle von $x^3$", as the checker noted.

## Not applied

- **F28** (suggestion, ch18_01.tex:390–391), "Zu genau diesem Ausdruck wird die untere Nullstelle …": the rewrite
  makes "die untere Nullstelle" the subject, so the "sie" of the next sentence ("Für $\Delta V=\ldots$ beträgt sie
  $\val{s181-sl-so2}\,E_1$"), which means the second-order correction, now reads first as the lower root $E_-$; the
  sentence after it then compares that value with the drop of $E_-$. An ambiguous pronoun of the kind rule (b) guards
  against, and the reading changes what the sentence says (d). The current "Genau das wird aus der unteren Nullstelle
  …" keeps "die Korrektur zweiter Ordnung" as the referent.

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 36 | 66 | 102 |
| Applied | 36 | 65 | 101 |
| Not applied | 0 | 1 | 1 |

## Checks

- `python -I tools\numbers_de.py ch18` (from `translations/de`): "numbers_de: 13 file(s), 0 with problems".
- Braces: `{`/`}` counts of every `src/ch18*.tex` file equal those at HEAD and balance (e.g. ch18_01 449/449,
  ch18_02 514/514, ch18_03 327/327, ch18_04 597/597).
- Not built: the chapter lead runs the build and gate.

## Files changed

`translations/de/src/ch18_01.tex`, `ch18_01_practice.tex`, `ch18_01_solutions.tex`, `ch18_02.tex`,
`ch18_02_practice.tex`, `ch18_02_solutions.tex`, `ch18_03.tex`, `ch18_03_practice.tex`, `ch18_03_solutions.tex`,
`ch18_04.tex`, `ch18_04_practice.tex`, `ch18_04_solutions.tex`; no strings file.
