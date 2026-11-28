# Fluency fixes, Chapter 15 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the differences in
  `translations/de/agents/fluency_run_brief.md` step 2
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch15/fluency_flags.md` (139 flags: 42 should-fix, 97 suggestions)
- Method: a Python script parsed the flag file and replaced each **Now** with its **Proposed** text, in flag order,
  after each flag had been judged in context (German file, and the English in `book/src/ch15*.tex` where the
  meaning could shift). Every **Now** was found exactly once; none had been changed by another agent today (the
  Chapter 15 files had no uncommitted edits before this run).

## Applied

136 flags, each exactly as written: F1–F21, F23–F60, F62–F95, F97–F139.

Notes on judged cases:

- F20 drops the formula `$\langle p\rangle=0$` and keeps the word "null"; the statement and the value are unchanged,
  so (c) does not apply.
- F6, F8, F76: the sentence is restructured (F6 states the boundary condition through "Eine Lösung muss sie … erfüllen";
  F76 makes "die Wellenfunktion" the subject instead of "sie" for the exponentials); checked against the English, the
  statement is the same.
- F117: the new "in den" can only point to "Bereich" by sense ("Abschnitt" is grammatically possible but absurd);
  applied.

## Not applied

| Flag | Severity | Reason |
| --- | --- | --- |
| F22 (ch15_01.tex:235–237) | suggestion | (b): in "gleich welche Form die Wände oder die Mulde haben, in denen das Teilchen festgehalten wird", the plural "denen" can point to "die Wände" alone or to "Wände oder Mulde"; read with the walls alone it says the particle is held *in* the walls. The English ("the walls or the well that hold the particle") is left as it was. |
| F61 (ch15_02.tex:179–181) | suggestion | Listed "For OS" in the flag file ("darf" makes the constant an allowance). |
| F96 (ch15_02_solutions.tex:18–20) | suggestion | Listed "For OS" in the flag file (keeps "accidental" only once; OS may prefer "Zufall"). |

## Counts

| | should-fix | suggestion | total |
| --- | ---: | ---: | ---: |
| Applied | 42 | 94 | 136 |
| Not applied | 0 | 3 | 3 |
| **Total** | **42** | **97** | **139** |

## Checks

- `python -I tools\numbers_de.py ch15` (from `translations/de`): "numbers_de: 10 file(s), 0 with problems".
- Braces: the `{`/`}` balance of each of the nine changed files is 0 before and after (script count).
- Files changed: `translations/de/src/ch15_01.tex`, `ch15_01_practice.tex`, `ch15_01_solutions.tex`, `ch15_02.tex`,
  `ch15_02_practice.tex`, `ch15_02_solutions.tex`, `ch15_03.tex`, `ch15_03_practice.tex`, `ch15_03_solutions.tex`
  (239 lines changed); `ch15_opener.tex` and the strings were not touched.
- Not built (per brief: the chapter lead runs the builds one at a time).
