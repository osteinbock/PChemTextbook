# Fluency fixes, Chapter 17 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the differences of
  `translations/de/agents/fluency_run_brief.md` (prompt version 1), step 2
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch17/fluency_flags.md` (151 flags: 68 should-fix, 83 suggestions)
- Method: a Python script parsed the flag file (151 headers, 151 flags parsed) and replaced each **Now** with its
  **Proposed** in flag order, reporting applied / already applied / not found / ambiguous. All 151 **Now** texts
  were found exactly once (the ch17 sources had no uncommitted edits from other agents today). Each flag was
  judged in context first, and the reworded passages were compared with the English in `book/src/ch17_*.tex`
  (spot checks on F5, F14, F32, F37, F62, F76, F97, F104, F138, F142, F143). A token check compared `\val`, `\SI`,
  `\num`, `\label`, `\ref`, `\eqref`, `\term`, typed numbers and inline math between Now and Proposed for every
  flag: no protected token changed; the only difference is F150, which repeats the plain math `$z$` in
  "die $z$-Komponente" (no number, no key).

## Applied (149)

| File | should-fix | suggestion |
| --- | --- | --- |
| ch17_opener.tex | none | F1 |
| ch17_01.tex | F2, F6, F12, F14, F15, F18, F19, F20, F24, F25, F26, F28, F29, F30, F31, F32, F34, F37, F38, F39, F40, F42, F45, F48 | F3, F4, F5, F7, F8, F9, F10, F11, F13, F16, F17, F21, F22, F23, F27, F33, F35, F36, F41, F43, F44, F46, F47, F49 |
| ch17_01_practice.tex | F51, F52, F53, F54, F57, F58 | F50, F56, F59 |
| ch17_01_solutions.tex | F60, F61, F62, F68, F69 | F63, F64, F65, F66, F67 |
| ch17_02.tex | F70, F71, F74, F75, F78, F81, F82, F84, F85, F89, F91, F97, F98, F100, F101, F104, F107 | F72, F73, F76, F77, F79, F80, F83, F86, F87, F88, F90, F92, F93, F94, F95, F96, F99, F102, F103, F105, F106 |
| ch17_02_practice.tex | none | F108 |
| ch17_02_solutions.tex | none | F109, F110, F111, F112 |
| ch17_03.tex | F113, F114, F115, F117, F120, F123, F124, F127, F132, F134, F136, F138, F142, F143, F145 | F116, F118, F119, F121, F122, F125, F126, F129, F130, F131, F133, F135, F137, F139, F140, F141, F144 |
| ch17_03_practice.tex | none | F146, F147, F148, F149 |
| ch17_03_solutions.tex | F151 | F150 |

All applied exactly as written. Notes from the review (none a reason to skip):
- F76 ("Ihre Einheit ist wie die von $Z^3r^2/a_0^3$ eine reziproke Länge"): the English says the units are those of
  $Z^3r^2/a_0^3$; the rewrite states the same fact (both are a reciprocal length).
- F143 ("Dipolübergang, von dem die gewöhnlichen starken Linien stammen"): renders "the kind that gives the ordinary
  strong lines"; same statement.
- F58: the "indem" clause becomes a separate instruction ("Setzen Sie dazu …"); the following "Drücken Sie beide …"
  still points to distance and value, since only "Ableitung" stands between.

## Not applied (2)

| Flag | Severity | Reason |
| --- | --- | --- |
| F55 (ch17_01_practice.tex:37–38, He⁺ and μ/mₑ) | suggestion | Listed under "For OS" in the flag file: the rewrite chooses one reading of "for which" (the ion). For-OS flags are not applied (brief, step 2). |
| F128 (ch17_03.tex:250–251, spin–orbit "Ihr … sie") | suggestion | Listed under "For OS": the rewrite chooses the readings "its" = spin–orbit energy, "it" = coupling. Not applied for the same reason. |

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 68 | 83 | 151 |
| Applied | 68 | 81 | 149 |
| Not applied | 0 | 2 | 2 |

The checker's recurring forms for a book-wide string scan ("den Abschnitt~\ref", "die die", personified tools) were
not scanned beyond the flags here; that is outside this fixer's files.

## Checks after the edits

- Numbers: `python -I tools\numbers_de.py ch17` (from `translations/de`): **10 file(s), 0 with problems**
  (`\val` keys: ch17_01 110, ch17_01_practice 23, ch17_01_solutions 83, ch17_02 92, ch17_02_practice 8,
  ch17_02_solutions 79, ch17_03 97, ch17_03_practice 23, ch17_03_solutions 86, ch17_opener 1; all ok).
- Balance against HEAD, all ten files: `{`/`}`, `\[`/`\]` and `$` parity unchanged; parentheses still balanced (more
  pairs, from the parenthesized values).
- Not built here: the chapter lead runs the build and gate (`de_flu_ch17`).

## Files changed

`translations/de/src/ch17_opener.tex`, `ch17_01.tex`, `ch17_01_practice.tex`, `ch17_01_solutions.tex`,
`ch17_02.tex`, `ch17_02_practice.tex`, `ch17_02_solutions.tex`, `ch17_03.tex`, `ch17_03_practice.tex`,
`ch17_03_solutions.tex`; no strings file. This report.
