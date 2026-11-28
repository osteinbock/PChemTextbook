# Fluency fixes, Chapter 8 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the differences in
  `translations/de/agents/fluency_run_brief.md` step 2 (prompt version 1)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch08/fluency_flags.md` (140 F-flags: 48 should-fix, 92 suggestions; none "for OS")
- Method: a Python script parsed the flags, confirmed that each Now occurs exactly once in its file (all Chapter 8
  files use LF line endings), checked for overlapping spans and for a Now inside another flag's Proposed (none), and
  replaced Now with Proposed from the end of each file backward. The script then compared, per flag and per edited
  file, the multisets of `\val`, `\SI`, `\ref`, `\eqref`, `\label` and `\term`, the digit count outside macro keys,
  and the `$` count. Every flag was read in its German context; the doubtful ones (F7, F9, F26, F35, F47, F50, F56,
  F78, F85, F86, F99, F119, F128, F130 and others) were checked against the English in `book/src/ch08*.tex`. The
  uncommitted edit of today in `ch08_03.tex` (solubility product paragraph) was kept; the checker had read it, and
  every Now was still present.

## Result

139 of 140 flags applied as written; 1 not applied.

Exceptions met:

- (a) Now text no longer in the file: none (all 140 found exactly once).
- (b) Proposed text leaves an ambiguous relative pronoun: none. The new relatives (F8 "welche … hätten", F21 "das …
  den Wert hat", F33 "die den meisten Chemikern", F36 "von der", F50 "die ebenfalls", F68 "mit der", F84 "der alle
  seine Spezies", F95 "in der sich", F103 "bei der sich") are settled by case, number or preposition.
- (c) Change to a `\val`, `\SI`, label, `\ref`, `\term` or number: none. Macro multisets and digit counts are
  unchanged in all 12 edited files. The one intended difference: F128 adds `$Q$` once (two `$`), as the checker
  noted; the result reads cleanly ("die Expansion dagegen über $Q$: Im Augenblick der Expansion halbiert sich $Q$,
  sodass $Q<K$ ist …"). F116 reorders two `\val` without changing them.
- (d) Changes what the sentence says: **F78**. English "The constant pK' is an apparent one" names an apparent
  (conditional) constant, German "scheinbare Konstante". The proposal "Die Konstante $\mathrm{p}K'$ ist scheinbar:"
  makes "scheinbar" predicative, which in German reads as "only seemingly a constant". Left as it was.

## Flags

| Flag | File | Severity | Status |
| --- | --- | --- | --- |
| F1 | ch08_01.tex | suggestion | applied |
| F2 | ch08_01.tex | should-fix | applied |
| F3 | ch08_01.tex | suggestion | applied |
| F4 | ch08_01.tex | should-fix | applied |
| F5 | ch08_01.tex | suggestion | applied |
| F6 | ch08_01.tex | suggestion | applied |
| F7 | ch08_01.tex | suggestion | applied |
| F8 | ch08_01.tex | suggestion | applied |
| F9 | ch08_01.tex | suggestion | applied |
| F10 | ch08_01.tex | should-fix | applied |
| F11 | ch08_01.tex | suggestion | applied |
| F12 | ch08_01.tex | suggestion | applied |
| F13 | ch08_01.tex | should-fix | applied |
| F14 | ch08_01.tex | suggestion | applied |
| F15 | ch08_01.tex | suggestion | applied |
| F16 | ch08_01.tex | suggestion | applied |
| F17 | ch08_01.tex | suggestion | applied |
| F18 | ch08_01.tex | should-fix | applied |
| F19 | ch08_01.tex | suggestion | applied |
| F20 | ch08_01.tex | should-fix | applied |
| F21 | ch08_01.tex | should-fix | applied |
| F22 | ch08_01.tex | should-fix | applied |
| F23 | ch08_01.tex | should-fix | applied |
| F24 | ch08_01.tex | suggestion | applied |
| F25 | ch08_01.tex | suggestion | applied |
| F26 | ch08_01.tex | should-fix | applied |
| F27 | ch08_01.tex | should-fix | applied |
| F28 | ch08_01.tex | should-fix | applied |
| F29 | ch08_01.tex | should-fix | applied |
| F30 | ch08_01.tex | should-fix | applied |
| F31 | ch08_01.tex | suggestion | applied |
| F32 | ch08_01.tex | suggestion | applied |
| F33 | ch08_01.tex | should-fix | applied |
| F34 | ch08_01.tex | suggestion | applied |
| F35 | ch08_01.tex | suggestion | applied |
| F36 | ch08_02.tex | should-fix | applied |
| F37 | ch08_02.tex | suggestion | applied |
| F38 | ch08_02.tex | suggestion | applied |
| F39 | ch08_02.tex | should-fix | applied |
| F40 | ch08_02.tex | suggestion | applied |
| F41 | ch08_02.tex | should-fix | applied |
| F42 | ch08_02.tex | suggestion | applied |
| F43 | ch08_02.tex | should-fix | applied |
| F44 | ch08_02.tex | suggestion | applied |
| F45 | ch08_02.tex | should-fix | applied |
| F46 | ch08_02.tex | suggestion | applied |
| F47 | ch08_02.tex | suggestion | applied |
| F48 | ch08_02.tex | should-fix | applied |
| F49 | ch08_02.tex | suggestion | applied |
| F50 | ch08_02.tex | should-fix | applied |
| F51 | ch08_02.tex | should-fix | applied |
| F52 | ch08_02.tex | suggestion | applied |
| F53 | ch08_02.tex | suggestion | applied |
| F54 | ch08_02.tex | suggestion | applied |
| F55 | ch08_02.tex | suggestion | applied |
| F56 | ch08_02.tex | should-fix | applied |
| F57 | ch08_02.tex | suggestion | applied |
| F58 | ch08_02.tex | suggestion | applied |
| F59 | ch08_03.tex | suggestion | applied |
| F60 | ch08_03.tex | suggestion | applied |
| F61 | ch08_03.tex | suggestion | applied |
| F62 | ch08_03.tex | should-fix | applied |
| F63 | ch08_03.tex | suggestion | applied |
| F64 | ch08_03.tex | should-fix | applied |
| F65 | ch08_03.tex | suggestion | applied |
| F66 | ch08_03.tex | should-fix | applied |
| F67 | ch08_03.tex | suggestion | applied |
| F68 | ch08_03.tex | should-fix | applied |
| F69 | ch08_03.tex | suggestion | applied |
| F70 | ch08_03.tex | suggestion | applied |
| F71 | ch08_03.tex | suggestion | applied |
| F72 | ch08_03.tex | should-fix | applied |
| F73 | ch08_03.tex | suggestion | applied |
| F74 | ch08_03.tex | suggestion | applied |
| F75 | ch08_03.tex | should-fix | applied |
| F76 | ch08_03.tex | suggestion | applied |
| F77 | ch08_03.tex | suggestion | applied |
| F78 | ch08_03.tex | suggestion | not applied: (d), predicative "ist scheinbar" reads as "only seemingly", not as the apparent constant of the English |
| F79 | ch08_03.tex | suggestion | applied |
| F80 | ch08_03.tex | suggestion | applied |
| F81 | ch08_03.tex | suggestion | applied |
| F82 | ch08_03.tex | suggestion | applied |
| F83 | ch08_03.tex | suggestion | applied |
| F84 | ch08_03.tex | should-fix | applied |
| F85 | ch08_03.tex | should-fix | applied |
| F86 | ch08_03.tex | suggestion | applied |
| F87 | ch08_03.tex | should-fix | applied |
| F88 | ch08_03.tex | should-fix | applied |
| F89 | ch08_03.tex | suggestion | applied |
| F90 | ch08_03.tex | suggestion | applied |
| F91 | ch08_03.tex | suggestion | applied |
| F92 | ch08_03.tex | suggestion | applied |
| F93 | ch08_03.tex | suggestion | applied |
| F94 | ch08_04.tex | suggestion | applied |
| F95 | ch08_04.tex | should-fix | applied |
| F96 | ch08_04.tex | suggestion | applied |
| F97 | ch08_04.tex | suggestion | applied |
| F98 | ch08_04.tex | should-fix | applied |
| F99 | ch08_04.tex | suggestion | applied |
| F100 | ch08_04.tex | suggestion | applied |
| F101 | ch08_04.tex | suggestion | applied |
| F102 | ch08_04.tex | suggestion | applied |
| F103 | ch08_04.tex | suggestion | applied |
| F104 | ch08_04.tex | suggestion | applied |
| F105 | ch08_04.tex | suggestion | applied |
| F106 | ch08_04.tex | suggestion | applied |
| F107 | ch08_04.tex | should-fix | applied |
| F108 | ch08_04.tex | should-fix | applied |
| F109 | ch08_04.tex | suggestion | applied |
| F110 | ch08_04.tex | should-fix | applied |
| F111 | ch08_04.tex | should-fix | applied |
| F112 | ch08_04.tex | should-fix | applied |
| F113 | ch08_04.tex | suggestion | applied |
| F114 | ch08_04.tex | suggestion | applied |
| F115 | ch08_04.tex | suggestion | applied |
| F116 | ch08_04.tex | suggestion | applied |
| F117 | ch08_04.tex | should-fix | applied |
| F118 | ch08_01_practice.tex | should-fix | applied |
| F119 | ch08_01_practice.tex | should-fix | applied |
| F120 | ch08_01_practice.tex | suggestion | applied |
| F121 | ch08_01_solutions.tex | suggestion | applied |
| F122 | ch08_01_solutions.tex | suggestion | applied |
| F123 | ch08_02_practice.tex | suggestion | applied |
| F124 | ch08_02_practice.tex | suggestion | applied |
| F125 | ch08_02_practice.tex | suggestion | applied |
| F126 | ch08_02_solutions.tex | suggestion | applied |
| F127 | ch08_02_solutions.tex | should-fix | applied |
| F128 | ch08_02_solutions.tex | should-fix | applied (adds `$Q$` once, intended) |
| F129 | ch08_03_practice.tex | suggestion | applied |
| F130 | ch08_03_practice.tex | should-fix | applied |
| F131 | ch08_03_practice.tex | suggestion | applied |
| F132 | ch08_03_practice.tex | suggestion | applied |
| F133 | ch08_03_practice.tex | suggestion | applied |
| F134 | ch08_03_solutions.tex | suggestion | applied |
| F135 | ch08_04_practice.tex | suggestion | applied |
| F136 | ch08_04_practice.tex | suggestion | applied |
| F137 | ch08_04_solutions.tex | suggestion | applied |
| F138 | ch08_04_solutions.tex | suggestion | applied |
| F139 | ch08_04_solutions.tex | should-fix | applied |
| F140 | ch08_04_solutions.tex | suggestion | applied |

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 48 | 92 | 140 |
| Applied | 48 | 91 | 139 |
| Not applied | 0 | 1 (F78) | 1 |

Files edited: 12 (`ch08_01` … `ch08_04`, their practice and solutions files; `ch08_opener.tex` had no flags).
No `strings/ch08_*.py` edited (no flag names a string).

## numbers_de

`python -I tools/numbers_de.py ch08` (from `translations/de`): 13 files, 0 with problems.

## Build and gate

By the chapter lead, 2026-11-24 12:17–12:27 ET, job `de_flu_ch08` (`.\build_de.ps1 -Chapters 8 -Job de_flu_ch08`, then `.\gate_de.ps1`):

- Build: print and HTML without errors; 0 English fallbacks; German pass of the HTML 0 problems; overfull boxes 1 (3.97 pt, lines 320–333 of a wrapper; also in de21b_ch08, not caused by these edits).
- **GATE PASSED**: veraPDF PDF/UA-2 PASS; axe-core 48 runs, 0 violations, 0 pages wider than 320 px; reflow 12 pages, FAIL 0, OVERHANG 0, OK-SCROLL 3; numbers_de 13 files, 0 with problems.
- Pages: 28, against 28 in the last gated build of the chapter, de21b_ch08 (2026-11-24, the number-heavy set).
