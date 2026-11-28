# Fluency fixes, Chapter 6 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the changes of
  `translations/de/agents/fluency_run_brief.md` step 2 (prompt version 1, 2026-11-24)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch06/fluency_flags.md` (F1–F128; 51 should-fix, 77 suggestions; one item "for OS")
- Method: a Python script parsed the 128 flags, confirmed each **Now** as a unique substring of its file (all 128
  found once; no flag had been applied before; none overlapped another), compared the `\val`, `\ref`, `\eqref`,
  `\term`, `\label`, `\num`, `\engl` and `\SI` tokens, the units, the digits outside macros and the `$` count of Now
  against Proposed (identical for all 128), and replaced exactly. Before applying, each flag was read in context and
  the less obvious ones checked against `book/src/ch06_*.tex` (among them F7, F16, F30, F32, F38, F39, F41, F43, F77,
  F86, F95, F99, F128).
- No build run (the chapter lead builds and gates).

## Result

| Severity | Flags | Applied | Not applied |
| --- | --- | --- | --- |
| should-fix | 51 | 51 | 0 |
| suggestion | 77 | 77 | 0 |
| **Total** | **128** | **128** | **0** |

Not applied by reason: (a) Now text gone 0; (b) ambiguous pronoun 0; (c) macro or number change 0; (d) meaning
change 0. The "for OS" item (6.4, "sobald der Dampfdruck höchstens … erreicht", ch06_04.tex:427–430) has no proposal
and was not touched.

Should-fix applied: F2, F3, F6, F8, F9, F10, F16, F17, F18, F21, F22, F25, F28, F30, F33, F35, F38, F39, F43, F47,
F48, F49, F54, F55, F58, F59, F62, F65, F67, F70, F72, F73, F74, F77, F78, F80, F82, F85, F90, F91, F93, F95, F96,
F105, F109, F114, F115, F116, F120, F121, F126.

Suggestions applied: all others, F1 to F128 (77).

## Notes from the per-flag reading

- New relative and personal pronouns checked for rule (b): F5 "in denen" (only "Hauptbereiche"), F8 "die" (only
  "Kurve"), F59 "Sie liefert" (singular verb, so the equation, not "Zahlen"), F62 "mit der" (only
  "Druckänderung"), F67 "die" (only "Steigung"), F89 "die" (only "Person"), F109 "seine" (after "Der Kugelradius"),
  F113 "ihr Meniskus" (only "Flüssigkeit"), F128 "mit denen" (only "Energien"). None can point two ways.
- F75 keeps the existing "den Druck des Dampfes, der mit dem Feststoff im Gleichgewicht steht"; grammatically "der"
  could take "Druck", but only "Dampf" makes sense, and the clause is unchanged from before. The same phrase stands
  unflagged in 6.1 ("der Druck des Dampfes, der mit der Flüssigkeit im Gleichgewicht steht").
- F95 drops "diesen Punkt" ("die Absenkung um … K durch das Gewicht des Eises"); the preceding clause names the
  melting point, and the English ("the 1.6 K by which the weight of the ice lowers that point decides …") is kept in
  substance.
- F77 "macht … die Kurve steiler und gleicht so … aus" makes the steepening the means of the offset; the English
  ("which steepens it, cancels much of that fall") says the same.

## Checks after applying

- `python -I tools\numbers_de.py ch06` (from `translations/de`): 13 files, 0 with problems.
- All 12 edited files (`ch06_01` … `ch06_04`, with their practice and solutions files; the opener is unchanged):
  braces balanced (net 0, as before), the `\begin`/`\end` sequence identical to `HEAD`, and the multiset of `\val`,
  `\ref`, `\eqref`, `\term`, `\label`, `\num`, `\engl` and the number of `\SI` identical to `HEAD`. LF line endings
  kept. `git diff --stat`: 245 insertions, 247 deletions.
- No string file (`strings/ch06_*.py`) named by any flag; none touched.
