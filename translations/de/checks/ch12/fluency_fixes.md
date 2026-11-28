# Fluency fixes, Chapter 12 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences in step 2 of
  `translations/de/agents/fluency_run_brief.md`, prompt version 1)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch12/fluency_flags.md` (96 F-flags: 36 should-fix, 60 suggestions); OS's pilot
  judgment `translations/de/checks/ch10/fluency_sample_os.md`
- Method: a Python script parsed the flags (Where, Now, Proposed code blocks), mapped each Now to the file's own line
  endings (CRLF in `ch12_01*.tex` and `ch12_02*.tex`, LF in `ch12_opener.tex`), confirmed each Now occurs exactly
  once in the current file, replaced it with Proposed, and reported applied / not found. Every flag was first read
  in its German context and checked against the English in `book/src/ch12*.tex`. Overlap check: no flag's Now lies
  inside another flag's Now or Proposed (F53/F54 and F58/F59 are adjacent, not overlapping; applied in order).
  After the edits the script compared, per edited file, the multisets of `\val`, `\SI`, `\ref`, `\eqref`, `\label`
  and `\term`, the digits and the `$` count with the original.
- `ch12_02.tex` carried uncommitted edits from today by another agent (the Stokes–Einstein factors, lines 362–370);
  they were kept. F71 was written against that edited text and matched it exactly.

## Result

93 of 96 flags applied as written, 3 not applied. All 96 Now texts were found exactly once, so exception (a) did not
arise.

- (a) Now text no longer in the file: none.
- (b) Proposed leaves an ambiguous relative pronoun: none. (F37 is listed under (d), but it is the same kind of fault:
  a pronoun that can point to two nouns.)
- (c) Would change a `\val`, `\SI`, label, `\ref`, `\term` or a number: none. Macro multisets and digits are unchanged
  in all seven files. The `$` count of `ch12_01.tex` rises by 4, as intended: F7 writes `$J_\mathrm{B}$` for the
  pronoun "sie", and F14 repeats `$\langle v\rangle$` as the subject of the "denn" clause.
- (d) Changes what the text says: F37. With "Verwenden Sie den Durchmesser aus Beispiel …" placed after the question,
  the next sentence, "Geben Sie ihn in Pascal und in bar an", would point "ihn" to the diameter instead of the
  pressure.
- For OS, not applied: F31, F83.

## Flags

| Flag | File | Severity | Status |
| --- | --- | --- | --- |
| F1 | ch12_opener.tex | suggestion | applied |
| F2 | ch12_01.tex | suggestion | applied |
| F3 | ch12_01.tex | suggestion | applied |
| F4 | ch12_01.tex | should-fix | applied |
| F5 | ch12_01.tex | suggestion | applied |
| F6 | ch12_01.tex | should-fix | applied |
| F7 | ch12_01.tex | suggestion | applied |
| F8 | ch12_01.tex | suggestion | applied |
| F9 | ch12_01.tex | suggestion | applied |
| F10 | ch12_01.tex | suggestion | applied |
| F11 | ch12_01.tex | should-fix | applied |
| F12 | ch12_01.tex | suggestion | applied |
| F13 | ch12_01.tex | suggestion | applied |
| F14 | ch12_01.tex | should-fix | applied |
| F15 | ch12_01.tex | suggestion | applied |
| F16 | ch12_01.tex | should-fix | applied |
| F17 | ch12_01.tex | suggestion | applied |
| F18 | ch12_01.tex | suggestion | applied |
| F19 | ch12_01.tex | suggestion | applied |
| F20 | ch12_01.tex | should-fix | applied |
| F21 | ch12_01.tex | suggestion | applied |
| F22 | ch12_01.tex | should-fix | applied |
| F23 | ch12_01.tex | should-fix | applied |
| F24 | ch12_01.tex | should-fix | applied |
| F25 | ch12_01.tex | should-fix | applied |
| F26 | ch12_01.tex | suggestion | applied |
| F27 | ch12_01.tex | should-fix | applied |
| F28 | ch12_01.tex | suggestion | applied |
| F29 | ch12_01.tex | suggestion | applied |
| F30 | ch12_01.tex | should-fix | applied |
| F31 | ch12_01_practice.tex | suggestion | not applied: for OS |
| F32 | ch12_01_practice.tex | suggestion | applied |
| F33 | ch12_01_practice.tex | should-fix | applied |
| F34 | ch12_01_practice.tex | suggestion | applied |
| F35 | ch12_01_practice.tex | should-fix | applied |
| F36 | ch12_01_practice.tex | should-fix | applied |
| F37 | ch12_01_practice.tex | suggestion | not applied (d): the following "Geben Sie ihn … an" would point to the diameter, not the pressure |
| F38 | ch12_01_solutions.tex | suggestion | applied |
| F39 | ch12_01_solutions.tex | suggestion | applied |
| F40 | ch12_01_solutions.tex | suggestion | applied |
| F41 | ch12_01_solutions.tex | suggestion | applied |
| F42 | ch12_01_solutions.tex | suggestion | applied |
| F43 | ch12_01_solutions.tex | should-fix | applied |
| F44 | ch12_01_solutions.tex | should-fix | applied |
| F45 | ch12_01_solutions.tex | suggestion | applied |
| F46 | ch12_02.tex | suggestion | applied |
| F47 | ch12_02.tex | should-fix | applied |
| F48 | ch12_02.tex | suggestion | applied |
| F49 | ch12_02.tex | suggestion | applied |
| F50 | ch12_02.tex | suggestion | applied |
| F51 | ch12_02.tex | suggestion | applied |
| F52 | ch12_02.tex | should-fix | applied |
| F53 | ch12_02.tex | suggestion | applied |
| F54 | ch12_02.tex | should-fix | applied |
| F55 | ch12_02.tex | should-fix | applied |
| F56 | ch12_02.tex | suggestion | applied |
| F57 | ch12_02.tex | suggestion | applied |
| F58 | ch12_02.tex | should-fix | applied |
| F59 | ch12_02.tex | should-fix | applied |
| F60 | ch12_02.tex | should-fix | applied |
| F61 | ch12_02.tex | should-fix | applied |
| F62 | ch12_02.tex | suggestion | applied |
| F63 | ch12_02.tex | suggestion | applied |
| F64 | ch12_02.tex | suggestion | applied |
| F65 | ch12_02.tex | should-fix | applied |
| F66 | ch12_02.tex | suggestion | applied |
| F67 | ch12_02.tex | suggestion | applied |
| F68 | ch12_02.tex | suggestion | applied |
| F69 | ch12_02.tex | suggestion | applied |
| F70 | ch12_02.tex | suggestion | applied |
| F71 | ch12_02.tex | suggestion | applied (on today's Stokes–Einstein text) |
| F72 | ch12_02.tex | suggestion | applied |
| F73 | ch12_02.tex | suggestion | applied |
| F74 | ch12_02.tex | suggestion | applied |
| F75 | ch12_02.tex | should-fix | applied |
| F76 | ch12_02.tex | should-fix | applied |
| F77 | ch12_02.tex | suggestion | applied |
| F78 | ch12_02.tex | suggestion | applied |
| F79 | ch12_02.tex | should-fix | applied |
| F80 | ch12_02.tex | should-fix | applied |
| F81 | ch12_02.tex | suggestion | applied |
| F82 | ch12_02.tex | should-fix | applied |
| F83 | ch12_02.tex | should-fix | not applied: for OS |
| F84 | ch12_02.tex | should-fix | applied |
| F85 | ch12_02.tex | suggestion | applied |
| F86 | ch12_02.tex | suggestion | applied |
| F87 | ch12_02.tex | suggestion | applied |
| F88 | ch12_02.tex | should-fix | applied |
| F89 | ch12_02_practice.tex | suggestion | applied |
| F90 | ch12_02_practice.tex | suggestion | applied |
| F91 | ch12_02_practice.tex | suggestion | applied |
| F92 | ch12_02_solutions.tex | should-fix | applied |
| F93 | ch12_02_solutions.tex | suggestion | applied |
| F94 | ch12_02_solutions.tex | should-fix | applied |
| F95 | ch12_02_solutions.tex | suggestion | applied |
| F96 | ch12_02_solutions.tex | suggestion | applied |

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 36 | 60 | 96 |
| Applied | 35 | 58 | 93 |
| Not applied, for OS | 1 (F83) | 1 (F31) | 2 |
| Not applied, (d) | 0 | 1 (F37) | 1 |

Files edited: `ch12_opener.tex`, `ch12_01.tex`, `ch12_01_practice.tex`, `ch12_01_solutions.tex`, `ch12_02.tex`,
`ch12_02_practice.tex`, `ch12_02_solutions.tex` (line endings kept: CRLF, opener LF). No strings file named by a
flag; none edited.

Two applied proposals are noted for the chapter lead without changing them, since neither meets (a)–(d): F23
("beides berücksichtigt die Abschätzung nicht") and F74 ("für diesen Strom in die Kontaktkugel, eine Stoffmenge an A
pro Zeiteinheit, den Ausdruck …", where the apposition now stands next to "Kontaktkugel") read correctly only by
sense, as the old wording did.

## numbers_de

`python -I tools/numbers_de.py ch12` (from `translations/de`): 7 files, 0 with problems (`\val` counts 142, 55, 124,
133, 40, 132, 2).

## Build and gate

By the chapter lead, 2026-11-24 12:52–12:57 ET, job `de_flu_ch12` (`.\build_de.ps1 -Chapters 12 -Job de_flu_ch12`, then `.\gate_de.ps1`):

- Build: print and HTML without errors; 0 English fallbacks; German pass of the HTML 0 problems; overfull boxes 0.
- **GATE PASSED**: veraPDF PDF/UA-2 PASS; axe-core 40 runs, 0 violations, 0 pages wider than 320 px; reflow 10 pages, FAIL 0, OVERHANG 0, OK-SCROLL 4; numbers_de 7 files, 0 with problems.
- Pages: 17, against 17 in the last gated build of the chapter, de21b_ch12 (2026-11-24, the number-heavy set).
