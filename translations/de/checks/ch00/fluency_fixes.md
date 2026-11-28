# Fluency fixes, Chapter 0 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences in
  `translations/de/agents/fluency_run_brief.md`, prompt version 1, step 2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch00/fluency_flags.md` (F1–F103: 37 should-fix, 66 suggestions)
- Read in full first: CLAUDE.md, the role file, the run brief, `translations/de/checks/ch10/fluency_sample_os.md`
- Method: a Python script parsed the flag file, matched each **Now** in its file (CRLF line endings handled), checked that
  every **Now** occurs exactly once, and replaced it with **Proposed**. Before applying, each flag was read in its German
  context and checked against the English in `book/src/ch00_*.tex` for rules (a)–(d) of the brief; a second script
  compared `\val`, `\SI`, `\ref`, `\label`, `\term`, `\engl`, math segments and digits between **Now** and **Proposed**.
- Not mine and left untouched: the uncommitted English 2.1 change in `ch00_01.tex` (RT reported in kJ only,
  `s01-RT-J` dropped; `checks/v21_changes.md`, "Second set"). It is still in place; the fluency edits sit on top.

## Result

All 103 flags applied as written. None was "for OS"; the checker's five rewrites listed "for OS's attention" (F2, F42,
F73, F81, F97) were judged under (d) and applied: each makes explicit what the English says (F81: the English "7 times
as thick" compares the soap films with Rayleigh's film; F97: the English "below it" is the exponential).

| Rule | Flags not applied |
| --- | --- |
| (a) Now text no longer in the file | none (every Now found exactly once) |
| (b) ambiguous relative pronoun in Proposed | none |
| (c) changes a `\val`, `\SI`, label, `\ref`, `\term` or number | none (macros, math and digits identical; F54 repeats the symbol $v_\mathrm{rms}$, no number) |
| (d) changes what the sentence says | none |

## Per flag

| Flag | File | Severity | Result |
| --- | --- | --- | --- |
| F1 | ch00_opener | suggestion | applied |
| F2 | ch00_opener | suggestion | applied (for OS's attention; "sie arbeitet mit" renders "with", meaning kept) |
| F3 | ch00_01 | suggestion | applied |
| F4 | ch00_01 | suggestion | applied |
| F5 | ch00_01 | suggestion | applied |
| F6 | ch00_01 | should-fix | applied |
| F7 | ch00_01 | suggestion | applied |
| F8 | ch00_01 | suggestion | applied |
| F9 | ch00_01 | suggestion | applied |
| F10 | ch00_01 | suggestion | applied |
| F11 | ch00_01 | should-fix | applied |
| F12 | ch00_01 | should-fix | applied |
| F13 | ch00_01 | should-fix | applied |
| F14 | ch00_01 | should-fix | applied |
| F15 | ch00_01 | suggestion | applied |
| F16 | ch00_01 | should-fix | applied |
| F17 | ch00_01 | should-fix | applied (adjacent to F16, no overlap) |
| F18 | ch00_01 | suggestion | applied |
| F19 | ch00_01 | should-fix | applied |
| F20 | ch00_01 | suggestion | applied |
| F21 | ch00_01 | suggestion | applied |
| F22 | ch00_01 | should-fix | applied |
| F23 | ch00_01 | should-fix | applied (note: "auf die" follows "Kalorien pro Tag" and could attach to it or to "Referenzmenge"; both readings name the same quantity, so nothing can be misread) |
| F24 | ch00_01 | should-fix | applied |
| F25 | ch00_01 | suggestion | applied |
| F26 | ch00_01 | should-fix | applied |
| F27 | ch00_01 | suggestion | applied |
| F28 | ch00_01 | should-fix | applied |
| F29 | ch00_01 | suggestion | applied |
| F30 | ch00_01 | should-fix | applied |
| F31 | ch00_01 | suggestion | applied (verb number settles "welche") |
| F32 | ch00_01 | suggestion | applied |
| F33 | ch00_01_practice | should-fix | applied |
| F34 | ch00_01_practice | suggestion | applied |
| F35 | ch00_01_solutions | suggestion | applied |
| F36 | ch00_02 | suggestion | applied |
| F37 | ch00_02 | suggestion | applied |
| F38 | ch00_02 | suggestion | applied |
| F39 | ch00_02 | should-fix | applied |
| F40 | ch00_02 | suggestion | applied |
| F41 | ch00_02 | suggestion | applied |
| F42 | ch00_02 | suggestion | applied (for OS's attention; the proportionality is kept as its own sentence) |
| F43 | ch00_02 | should-fix | applied |
| F44 | ch00_02 | suggestion | applied |
| F45 | ch00_02 | suggestion | applied |
| F46 | ch00_02 | should-fix | applied |
| F47 | ch00_02 | suggestion | applied |
| F48 | ch00_02 | suggestion | applied |
| F49 | ch00_02 | should-fix | applied |
| F50 | ch00_02 | suggestion | applied |
| F51 | ch00_02 | suggestion | applied |
| F52 | ch00_02 | suggestion | applied |
| F53 | ch00_02 | should-fix | applied |
| F54 | ch00_02 | should-fix | applied |
| F55 | ch00_02 | suggestion | applied |
| F56 | ch00_02 | should-fix | applied |
| F57 | ch00_02 | suggestion | applied |
| F58 | ch00_02 | suggestion | applied |
| F59 | ch00_02 | suggestion | applied |
| F60 | ch00_02 | suggestion | applied |
| F61 | ch00_02 | suggestion | applied |
| F62 | ch00_02 | suggestion | applied |
| F63 | ch00_02 | suggestion | applied |
| F64 | ch00_02_practice | suggestion | applied |
| F65 | ch00_02_practice | suggestion | applied |
| F66 | ch00_02_practice | suggestion | applied |
| F67 | ch00_02_solutions | suggestion | applied |
| F68 | ch00_02_solutions | suggestion | applied |
| F69 | ch00_02_solutions | suggestion | applied (adjacent to F68, no overlap) |
| F70 | ch00_02_solutions | should-fix | applied |
| F71 | ch00_02_solutions | suggestion | applied |
| F72 | ch00_03 | suggestion | applied |
| F73 | ch00_03 | suggestion | applied (for OS's attention; "einige" fronts the list, meaning kept) |
| F74 | ch00_03 | should-fix | applied |
| F75 | ch00_03 | should-fix | applied |
| F76 | ch00_03 | should-fix | applied |
| F77 | ch00_03 | should-fix | applied |
| F78 | ch00_03 | suggestion | applied |
| F79 | ch00_03 | should-fix | applied |
| F80 | ch00_03 | suggestion | applied |
| F81 | ch00_03 | should-fix | applied (for OS's attention; "wie sein Ölfilm" is what the English compares) |
| F82 | ch00_03 | suggestion | applied |
| F83 | ch00_03 | suggestion | applied |
| F84 | ch00_03 | suggestion | applied |
| F85 | ch00_03 | suggestion | applied |
| F86 | ch00_03 | should-fix | applied |
| F87 | ch00_03 | should-fix | applied |
| F88 | ch00_03 | should-fix | applied |
| F89 | ch00_03 | suggestion | applied |
| F90 | ch00_03 | suggestion | applied |
| F91 | ch00_03 | suggestion | applied |
| F92 | ch00_03 | suggestion | applied |
| F93 | ch00_03 | suggestion | applied |
| F94 | ch00_03 | should-fix | applied |
| F95 | ch00_03 | should-fix | applied |
| F96 | ch00_03 | suggestion | applied |
| F97 | ch00_03 | should-fix | applied (for OS's attention; "unter dem der Exponentialfunktion" is the English "below it") |
| F98 | ch00_03 | should-fix | applied (adjacent to F97, no overlap) |
| F99 | ch00_03 | suggestion | applied |
| F100 | ch00_03_practice | suggestion | applied |
| F101 | ch00_03_practice | suggestion | applied |
| F102 | ch00_03_solutions | suggestion | applied |
| F103 | ch00_03_solutions | should-fix | applied |

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| applied | 37 | 66 | 103 |
| not applied | 0 | 0 | 0 |

## Checks after applying

- `python -I tools\numbers_de.py ch00` (from `translations/de`): 10 files, 0 with problems.
- Against `HEAD` (script on all ten `src/ch00*.tex`): `\begin`/`\end` sequences unchanged in every file; braces balanced
  (net 0) in every file; `$` count even; `\val`, `\SI`, `\ref`, `\label`, `\term` multisets unchanged except
  `\val{s01-RT-J}` in `ch00_01.tex`, which the earlier English 2.1 edit removed (not this run). Line endings kept
  (CRLF files stay CRLF, the two LF files stay LF).
- Not built: the chapter lead runs the print/HTML build and the gate.
- Files edited: `translations/de/src/ch00_opener.tex`, `ch00_01.tex`, `ch00_01_practice.tex`, `ch00_01_solutions.tex`,
  `ch00_02.tex`, `ch00_02_practice.tex`, `ch00_02_solutions.tex`, `ch00_03.tex`, `ch00_03_practice.tex`,
  `ch00_03_solutions.tex`. No strings file was named by a flag.
