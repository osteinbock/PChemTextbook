# Fluency fixes, Chapter 16 (German edition)

- Fix applier: `translations/de/agents/fixer_de.md` with the differences in `translations/de/agents/fluency_run_brief.md`
  (step 2), prompt version 1
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch16/fluency_flags.md` (133 flags: 51 should-fix, 82 suggestions; none listed
  "for OS")
- Method: a Python script parsed the flags, checked that each **Now** occurs exactly once in its file, compared the
  `\val`, `\SI`, `\ref`, `\eqref`, `\label`, `\term` tokens and the numbers of **Now** and **Proposed** (identical in
  all 133), and replaced the flags in order, re-checking each **Now** after the earlier replacements (overlapping
  F25/F26 applied cleanly). Each flag was read in context and the doubtful ones against `book/src/ch16_*.tex`.
  The ch16 files had no uncommitted edits by other agents before this run.

## Applied (132)

All exactly as proposed.

- `ch16_01.tex`: F1–F33
- `ch16_01_practice.tex`: F34–F40
- `ch16_01_solutions.tex`: F41–F48
- `ch16_02.tex`: F49–F80
- `ch16_02_practice.tex`: F81–F82
- `ch16_02_solutions.tex`: F83–F88
- `ch16_03.tex`: F89–F101, F103–F119
- `ch16_03_practice.tex`: F120–F127
- `ch16_03_solutions.tex`: F128–F133

## Not applied (1)

- **F102** (ch16_03.tex:172, suggestion). Proposed "Dieselbe Prüfung für $l=2$ verlangt \ref{chl-ch16-rot-ltwo}."
  leaves subject and object unmarked (both feminine or neuter, nominative = accusative); the first reading is "the
  check demands the Challenge", the reverse of the English "The same check for $l=2$ is Challenge …" (criterion d,
  and the pilot's subject/object lesson). The current "Dieselbe Prüfung für $l=2$ ist \ref{…}." stays.

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 51 | 82 | 133 |
| Applied | 51 | 81 | 132 |
| Not applied | 0 | 1 | 1 |

## Checks

- `python -I tools\numbers_de.py ch16` (from `translations/de`): 10 files, **0 with problems** (`\val` counts:
  ch16_01 58, _01_practice 19, _01_solutions 88, ch16_02 82, _02_practice 15, _02_solutions 91, ch16_03 77,
  _03_practice 17, _03_solutions 125, opener 2).
- Braces: open minus close is 0 in each of the nine changed files, before and after.
- Not built here (the chapter lead runs the builds one at a time).

Files changed: `translations/de/src/ch16_01.tex`, `ch16_01_practice.tex`, `ch16_01_solutions.tex`, `ch16_02.tex`,
`ch16_02_practice.tex`, `ch16_02_solutions.tex`, `ch16_03.tex`, `ch16_03_practice.tex`, `ch16_03_solutions.tex`
(219 insertions, 222 deletions). No strings file touched.
