# Fluency fixes, Chapter 14 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the differences of
  `translations/de/agents/fluency_run_brief.md` (prompt version 1, 2026-11-24), step 2
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch14/fluency_flags.md` (F1–F109: 48 should-fix, 61 suggestions)
- Method: a Python script parsed the 109 flags and replaced each **Now** with its **Proposed** text, in order, with
  a uniqueness check before each replacement; a second pass confirmed every flag as "already applied". A token check
  compared `\val`, `\SI`, `\ref`, `\eqref`, `\label`, `\term`, every digit sequence and every inline math span between
  Now and Proposed: none lost or gained in any flag (only parentheses added, in F17, F26, F28, F43, F48, F72, F78,
  F105). The larger rewrites were read in context and checked against `book/src/ch14_*.tex` (F8, F11, F13, F14, F15,
  F20, F25, F31, F35, F54, F57, F60, F61, F96, F107 among them); none changes what the sentence says, and no
  Proposed text leaves a relative pronoun that can point to two nouns or be read as subject or object.
- The ch14 source files had no uncommitted edits by other agents before this run.

## Applied (109)

All flags, each exactly as written.

- Should-fix (48): F1, F4, F6, F7, F8, F9, F10, F12, F14, F15, F20, F23, F25, F27, F28, F31, F34, F36, F37, F38,
  F43, F44, F50, F53, F55, F56, F57, F58, F59, F61, F62, F68, F72, F78, F80, F82, F84, F87, F88, F91, F93, F94, F97,
  F100, F103, F104, F105, F109.
- Suggestions (61): F2, F3, F5, F11, F13, F16, F17, F18, F19, F21, F22, F24, F26, F29, F30, F32, F33, F35, F39, F40,
  F41, F42, F45, F46, F47, F48, F49, F51, F52, F54, F60, F63, F64, F65, F66, F67, F69, F70, F71, F73, F74, F75, F76,
  F77, F79, F81, F83, F85, F86, F89, F90, F92, F95, F96, F98, F99, F101, F102, F106, F107, F108.

F38 and F109 are applied as flags; the two "For OS" items in the flag file are separate points beyond them (the
`\term{Wellenpaket}` form in F38, and the same "its square" ambiguity in English 2.1 for F109) and are left for OS.

## Not applied (0)

None.

## Counts

| | Applied | Not applied |
| --- | --- | --- |
| Should-fix | 48 | 0 |
| Suggestion | 61 | 0 |
| Total | 109 | 0 |

## Checks

- `python -I tools\numbers_de.py ch14` (from `translations/de`): **13 file(s), 0 with problems**.
- Braces: `{` and `}` counts per file equal those at HEAD in all 13 files.
- Line endings: the script first wrote `ch14_02.tex`, `ch14_03.tex` and `ch14_04.tex` with LF endings (Python's
  universal newlines); their HEAD versions use CRLF throughout, so they were converted back to CRLF. `git diff --stat`
  now shows only the flag edits (185 insertions, 188 deletions over 13 files).
- Not built (the chapter lead runs the builds).

## Files changed

`translations/de/src/ch14_opener.tex`, `ch14_01.tex`, `ch14_02.tex`, `ch14_03.tex`, `ch14_04.tex`,
`ch14_01_practice.tex`, `ch14_02_practice.tex`, `ch14_03_practice.tex`, `ch14_04_practice.tex`,
`ch14_01_solutions.tex`, `ch14_02_solutions.tex`, `ch14_03_solutions.tex`, `ch14_04_solutions.tex`; no strings file.
