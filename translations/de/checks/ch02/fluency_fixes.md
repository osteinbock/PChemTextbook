# Fluency fixes, Chapter 2 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences of
  `translations/de/agents/fluency_run_brief.md`, prompt version 1, step 2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch02/fluency_flags.md` (75 flags: 21 should-fix, 54 suggestions; 2 "For OS")
- Method: a Python script parsed the flags, found each **Now** text (line endings CRLF or LF as in the file), confirmed
  it unique, and replaced it with **Proposed**, keeping each file's line endings. Before applying, each flag was read
  in context and checked against the brief's exceptions (a)–(d) and against the English in `book/src/ch02_*.tex`.
  The Chapter 2 files were unchanged since HEAD before this run, so every **Now** text was present and unique.

## Result

All 75 flags applied as written. None met an exception:

- (a) Now text missing: none (all 75 found exactly once).
- (b) ambiguous relative pronoun left: none. Read closely: F17 ("Fallende Gewichte drehten Schaufeln", a main clause in
  normal order, no relative), F52 ("die mit Arbeit verbunden ist" can only be "Zustandsänderung"), F72 ("die es beim
  Austreten verrichtet": "die" = Arbeit, "es" = Gas), F74 ("durch die die Enthalpie …": the relative follows
  "Anziehung" directly and only it makes sense).
- (c) `\val`, `\SI`, `\label`, `\ref`, `\term` or numbers changed: none (checked by script: macro multisets, digits and
  `$` counts identical in every edited file).
- (d) meaning changed: none. Connectives the checker added ("positiv" F9, "also" F37/F42/F59, "nämlich" F44,
  "Entsprechend" F49) state what the English carries by context. F22/F50 render "opposing pressure" as "äußeren
  Druck"; the opposition is implied by "gegen". F56 changes "können wir … eliminieren" to "eliminieren wir"; same
  statement.

Overlaps: none. F26's Proposed contains its Now text (prefix "das ist "), so a re-run reports it as still "found";
it was applied once (checked in the diff).

| Flag | File | Severity | Status |
| --- | --- | --- | --- |
| F1 | ch02_opener | suggestion | applied |
| F2–F9 | ch02_01 | suggestion | applied |
| F10 | ch02_01 | should-fix | applied |
| F11, F12 | ch02_01 | suggestion | applied |
| F13 | ch02_01 | should-fix | applied |
| F14–F16 | ch02_01 | suggestion | applied |
| F17 | ch02_01 | should-fix | applied |
| F18–F20 | ch02_01 | suggestion | applied |
| F21 | ch02_01_solutions | suggestion | applied |
| F22–F26 | ch02_02 | suggestion | applied |
| F27 | ch02_02 | should-fix | applied |
| F28–F30 | ch02_02 | suggestion | applied |
| F31 | ch02_02 | should-fix | applied |
| F32–F35 | ch02_02 | suggestion | applied |
| F36 | ch02_02_practice | should-fix | applied |
| F37–F39 | ch02_03 | should-fix | applied |
| F40–F42 | ch02_03 | suggestion | applied |
| F43, F44 | ch02_03 | should-fix | applied |
| F45 | ch02_03 | suggestion | applied |
| F46 | ch02_03 | should-fix | applied |
| F47 | ch02_03 | suggestion | applied |
| F48 | ch02_04 | should-fix | applied |
| F49–F51 | ch02_04 | suggestion | applied |
| F52 | ch02_04 | should-fix | applied |
| F53, F54 | ch02_04 | suggestion | applied |
| F55 | ch02_04 | should-fix | applied |
| F56 | ch02_04 | suggestion | applied |
| F57 | ch02_04 | should-fix | applied |
| F58 | ch02_04 | suggestion | applied |
| F59–F61 | ch02_04 | should-fix | applied |
| F62 | ch02_04_solutions | suggestion | applied |
| F63–F71 | ch02_05 | suggestion | applied |
| F72 | ch02_05 | should-fix | applied |
| F73 | ch02_05 | suggestion | applied |
| F74 | ch02_05 | should-fix | applied |
| F75 | ch02_05_solutions | suggestion | applied |
| OS1 | ch02_01_solutions | for OS | not applied (for OS) |
| OS2 | ch02_04 | for OS | not applied (for OS) |

## Counts

| | applied | not applied |
| --- | --- | --- |
| should-fix | 21 | 0 |
| suggestion | 54 | 0 |
| **Total** | **75** | **0** |

For OS: 2, not applied.

## Checks after applying

- `python -I tools\numbers_de.py ch02` (from `translations/de`): 16 files, 0 with problems.
- Every edited file (ch02_opener, ch02_01, ch02_01_solutions, ch02_02, ch02_02_practice, ch02_03, ch02_04,
  ch02_04_solutions, ch02_05, ch02_05_solutions): braces balanced (net 0, as at HEAD), `\begin`/`\end` sequence
  identical to HEAD, `\val`/`\SI`/`\label`/`\ref`/`\term` multisets identical, `$` count identical, digits outside
  macros identical; line endings preserved.
- Not built (the chapter lead runs the build and the gate).
