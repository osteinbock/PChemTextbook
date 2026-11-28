# Fixes, Chapter 19 (Spanish full run)

- **Fixer:** Spanish fix applier (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort, a
  fresh agent. Job `es_fix19`, 2026-11-24T23:02 ET.
- **Input:** `checks/ch19/check_flags.md` (52 flags: 33 should-fix, 19 suggestions, no errors).
- **Method:** a Python script read the flag file and replaced each Now string with its Proposed string, exactly, keeping
  each file's line endings (CRLF in `ch19_02.tex`, `ch19_03.tex`, `ch19_04.tex`, `strings/ch19_0{2,3,4}.py`; LF
  elsewhere). Every Now string was found exactly once before the run. Each flag was read in context against the English
  in `book/src/` first (E7, E41/E46/E48 "stretch alike" = proportional, E51 "drawn in by the attraction of the ions",
  E2, E39/E42 checked line by line); every replaced sentence was read once after the run.

## Orchestrator rulings applied

1. s-p "mixed order": *orden con mezcla s-p* at its first use (E27), *orden con mezcla* after it (E28, E30, E32-E34);
   the unmixed one stays *orden sin mezcla*. No *orden mezclado* is left in the chapter.
2. *los alrededores de los núcleos* (19.2, vicinity of the nuclei): kept; the once-only rule covers only the
   thermodynamic surroundings (*entorno*).
3. *se inclina hacia* (19.4, six uses): kept; for the native reviewer.

## Applied (52 of 52)

| File | Flags |
| --- | --- |
| `src/ch19_01.tex` | E1-E5 |
| `strings/ch19_01.py` | E6 |
| `src/ch19_02.tex` | E7-E15 |
| `src/ch19_02_practice.tex` | E16-E18 |
| `strings/ch19_02.py` | E19-E21 (placeholders #6, #15 unchanged) |
| `src/ch19_03.tex` | E22-E30 |
| `src/ch19_03_practice.tex` | E31, E32 |
| `src/ch19_03_solutions.tex` | E33, E34 |
| `src/ch19_04.tex` | E35-E45 |
| `src/ch19_04_practice.tex` | E46 |
| `src/ch19_04_solutions.tex` | E47-E51 |
| `strings/ch19_04.py` | E52 |

No flag touched a `\val`, `\SI`, `\label`, `\ref`, `\eqref`, `\term`, `\en` or placeholder, or typed a number. No
Proposed text leaves an ambiguous relative pronoun (E13 and E36 remove one, E51 removes *lo … él*). No approved
term-base form was replaced (*solapamiento*, *nivel*, *cantidad* kept in their senses; E15/E25 *costo* matches the
chapter's existing *costo*).

## Not applied

None.

## Source wording

The checker's two new "Source wording?" items ("the lower atom", 19.4; "reference states at zero", 19.1) were added
to `checks/ch19/english_issues.md` as items 4 and 5; its third item confirms the translator's item 3.

## Build and gate

**Not built.** All six slots in `build/locks/` were held from 23:02 to 23:21 ET (retried about every 2 minutes);
no slot was taken, no wait loop left running. `es_fix19` build, gate (7 checks) and `collisions_es.py` are still to
run: `.\build_es.ps1 -Chapters 19 -Job es_fix19`, `.\gate_es.ps1 -Chapters 19 -Job es_fix19`.
