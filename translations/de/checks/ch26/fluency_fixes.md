# Fluency fixes, Chapter 26 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences in step 2 of
  `translations/de/agents/fluency_run_brief.md`, prompt version 1)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch26/fluency_flags.md` (F1–F113: 48 should-fix, 65 suggestions)
- Method: a Python script parsed the 113 flags and replaced each **Now** with its **Proposed**, in order, after
  every **Now** had been confirmed as an exact, unique substring of its file. A second script compared `\val`,
  `\SI`, `\ref`, `\eqref`, `\label`, `\term`, digits and math between **Now** and **Proposed** for every flag: no
  macro, key or number changes (F30 only names $B$ for "Es"). Each flag was read in context, and the doubtful ones
  (F7, F13, F20, F25, F27, F41, F60, F61, F65, F66, F68, F75, F79, F86, F88, F90, F94, F99, F106, F110, F112)
  were checked against `book/src/ch26_*.tex`.
- The uncommitted edit by another agent in `ch26_01.tex:51` ("statistische Thermodynamik") was kept; F7 quotes and
  keeps it.

## Applied (110)

Should-fix (45): F1, F7, F13, F16, F17, F19, F20, F23, F26, F27, F28, F29, F31, F33, F38, F43, F45, F46, F47,
F48, F50, F59, F62, F65, F69, F70, F71, F73, F74, F76, F80, F83, F85, F86, F87, F89, F90, F95, F96, F101, F104,
F105, F106, F107, F112.

Suggestions (65): F2, F4, F5, F6, F8, F9, F10, F11, F12, F14, F15, F18, F21, F22, F24, F25, F30, F32, F34, F35,
F36, F37, F40, F41, F42, F44, F49, F51, F52, F53, F54, F55, F56, F57, F58, F60, F61, F63, F64, F66, F68, F72,
F75, F77, F78, F79, F81, F82, F84, F88, F91, F92, F93, F94, F97, F98, F99, F100, F102, F103, F108, F109, F110,
F111, F113.

All applied exactly as written; overlapping neighbors (F17/F18, F26/F27, F30/F31/F32, F42/F43, F70/F71,
F91/F92, F95/F96) applied in order without conflict. No flag was already applied and none was not found.

Remark (applied as written, not a ground for skipping): F66 opens the conditional with the indicative "Hatten
sich … begonnen" before "so behielte der Kristall"; the old relative clause had the same indicative. "Hätten"
would be the cleaner mood if the chapter lead or OS wants to touch it.

## Not applied (3)

All three are listed by the checker under "For OS"; the brief says such flags are not applied.

- **F3** (should-fix, `ch26_01.tex:13–14`): "ein reales Gas" → "ein wirkliches Gas". For OS: "reales Gas" is the
  book's term for a non-ideal gas, while the English "a real gas" here means an actual gas.
- **F39** (should-fix, `ch26_01_practice.tex:56–59`): split of the long "wobei … abhängt" clause. For OS: whether
  "$B^*$ depends on the temperature only through $T^*$" is given or part of the task.
- **F67** (should-fix, `ch26_02.tex:388–390`): figure legend without the article after the comma. For OS: the
  legend style is book-wide.

## Counts

| | applied | not applied | total |
| --- | --- | --- | --- |
| should-fix | 45 | 3 | 48 |
| suggestion | 65 | 0 | 65 |
| **total** | **110** | **3** | **113** |

## Checks

- `python -I tools\numbers_de.py ch26` (from `translations/de`): `numbers_de: 10 file(s), 0 with problems`.
- Braces: `{` and `}` counts unchanged in every changed file (ch26_opener 11/11, ch26_01 408/408,
  ch26_01_practice 143/143, ch26_02 552/552, ch26_02_practice 149/149, ch26_02_solutions 401/401, ch26_03
  843/843, ch26_03_practice 169/169, ch26_03_solutions 376/376).
- Not built here (the chapter lead runs the builds one at a time).

## Files changed

`translations/de/src/`: ch26_opener.tex, ch26_01.tex, ch26_01_practice.tex, ch26_02.tex, ch26_02_practice.tex,
ch26_02_solutions.tex, ch26_03.tex, ch26_03_practice.tex, ch26_03_solutions.tex (211 lines changed in all).
`ch26_01_solutions.tex` and `strings/ch26_*.py` are untouched (no flags).
