# Fluency fixes, Chapter 27 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the differences in
  `translations/de/agents/fluency_run_brief.md` (prompt version 1, 2026-11-24), step 2
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch27/fluency_flags.md` (F1–F95: 33 should-fix, 62 suggestions)
- Method: a Python script parsed the 95 flags and replaced each **Now** with its **Proposed** text, in flag order,
  after each flag was read in context and checked against `book/src/ch27_01.tex` and `ch27_02.tex` (and the
  practice and solution files where needed). Every **Now** was found exactly once; the Chapter 27 files had no
  uncommitted edits by other agents before this run, so no flag fell under rule (a). After the run, every applied
  **Proposed** text is present in its file and no **Now** text of an applied flag remains.

## Applied (91)

Should-fix (33, all): F2, F3, F8, F9, F10, F12, F14, F23, F28, F29, F33, F34, F37, F40, F41, F43, F44, F49, F51,
F53, F54, F55, F57, F59, F63, F64, F65, F66, F67, F69, F70, F75, F76.

Suggestions (58): F1, F4, F5, F6, F7, F11, F13, F15, F16, F17, F18, F20, F21, F22, F24, F25, F26, F27, F30, F31,
F32, F35, F36, F38, F39, F42, F45, F46, F48, F50, F52, F56, F58, F60, F61, F62, F68, F71, F72, F73, F74, F77, F78,
F80, F81, F82, F83, F84, F85, F86, F87, F88, F89, F90, F91, F93, F94, F95.

Each was applied exactly as written. Points checked on the way: the relative pronouns left by F1, F3, F20, F43, F53,
F57, F72 and F82 each have one possible antecedent by gender or number; F17 ("Annahmen, die Herleitung … nennt")
is fixed by the singular verb; F69 starts a sentence with "Gleichung~\ref{…}" (spelled out at the start, as in
the rest of the book); F44 keeps that the probability of the activated state was computed with statistical
thermodynamics, now as Eyring's own step, as the English implies.

## Not applied (4, all suggestions)

| Flag | File | Reason |
| --- | --- | --- |
| F19 | ch27_01.tex | Listed "For OS" by the checker (item 1: "hindurchsickert" → "tunnelt"). The flag also splits the ", und ein Komplex" chain; that part could be applied on its own if OS keeps "hindurchsickert". |
| F79 | ch27_02.tex | Listed "For OS" (item 2: "die Besetzung der Zustände der Reaktanten bleibt im thermischen Gleichgewicht"). |
| F92 | ch27_02_solutions.tex | Listed "For OS" together with F79; both places should change together. |
| F47 | ch27_02.tex | Rule (d). In "eine Halbwertszeit von etwa … Stunden, die des gewöhnlichen Arzneistoffs etwa … Stunden" the elliptic "die" reads most naturally as "die [Halbwertszeit] des gewöhnlichen Arzneistoffs", the half-life of the drug itself. The English (and the current German "bei denen des gewöhnlichen Arzneistoffs") gives the half-lives of the drug's active breakdown products. |

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 33 | 62 | 95 |
| Applied | 33 | 58 | 91 |
| Not applied | 0 | 4 | 4 |

## Checks

- `python -I tools\numbers_de.py ch27` (from `translations/de`, after the edits):
  `numbers_de: 7 file(s), 0 with problems` (\val counts: ch27_01 94, ch27_01_practice 28, ch27_01_solutions 150,
  ch27_02 111, ch27_02_practice 51, ch27_02_solutions 180, opener 0).
- Against `HEAD`, for every Chapter 27 source file: the multiset of `\val`, `\SI`, `\ref`, `\eqref`, `\label` and
  `\term` arguments is unchanged, the digits outside those macros are unchanged, and braces, parentheses and
  brackets balance as before (net 0 in every file).
- Files changed: `translations/de/src/ch27_01.tex`, `ch27_01_practice.tex`, `ch27_01_solutions.tex`,
  `ch27_02.tex`, `ch27_02_practice.tex`, `ch27_02_solutions.tex`. No string file named by a flag; `ch27_opener.tex`
  had no flags.
- Not built (per the brief to this fixer, the chapter lead runs the build and gate).
