# Fluency fixes, Chapter 24 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the differences of the run brief
  `translations/de/agents/fluency_run_brief.md` (prompt version 1, 2026-11-24)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch24/fluency_flags.md` (F1–F116; 39 should-fix, 77 suggestions; "For OS": none)
- Method: a Python script parsed every flag, checked that each **Now** occurs exactly once in its file, compared the
  `\val`, `\SI`, `\ref`, `\eqref`, `\label`, `\term` tokens and digits of **Now** and **Proposed**, replaced **Now**
  by **Proposed** in sequence, and wrote the files back as UTF-8 with their own (LF) line endings. A second run found
  all 116 **Proposed** texts in place. The decisions agent had finished (`decisions_2026-11-24.md` ends with DONE;
  Chapter 24 had no change from it), and all 116 **Now** texts were still in the files as quoted.
- Each flag was read in context; the doubtful ones were checked against the English in `book/src/ch24_*.tex`
  (F31 "close to the proton itself", F49 "does for its three protons", F55 "estimated from this example and Table",
  F74 "To see how", F110 "the shortest record that resolves them") and against the German context (F17, F64, F75,
  F87, F94, F96).
- Not built or gated here: the chapter lead runs the build and gate.

## Applied

All 116 flags, each exactly as written:

- Should-fix (39): F2, F4, F6, F10, F14, F15, F19, F21, F25, F26, F32, F35, F37, F38, F41, F46, F48, F52, F53, F54,
  F58, F69, F73, F77, F78, F82, F85, F87, F91, F95, F96, F98, F99, F101, F102, F103, F108, F110, F112.
- Suggestions (77): F1, F3, F5, F7, F8, F9, F11, F12, F13, F16, F17, F18, F20, F22, F23, F24, F27, F28, F29, F30,
  F31, F33, F34, F36, F39, F40, F42, F43, F44, F45, F47, F49, F50, F51, F55, F56, F57, F59, F60, F61, F62, F63, F64,
  F65, F66, F67, F68, F70, F71, F72, F74, F75, F76, F79, F80, F81, F83, F84, F86, F88, F89, F90, F92, F93, F94, F97,
  F100, F104, F105, F106, F107, F109, F111, F113, F114, F115, F116.

Notes on judgment:

- F78: the only token difference is the subscript 1 of the added subject `$\vect{B}_1$`, a symbol already in the
  sentence, not a number (as the checker noted). Applied.
- F55: the rewrite ties "schätzen … ab" to the shifts only; the table holds only shifts, and "auf dieselbe Weise"
  keeps the method for areas and multiplicities, so the statement is unchanged. Applied.
- F75: "ihren Betrag" after "(der $z$-Achse)": a possessive, not a relative pronoun; an axis has no magnitude and the
  next sentence continues with "sie" for the magnetization. Applied.
- No Proposed text leaves a relative pronoun with two possible antecedents or a subject/object ambiguity (checked
  F46, F52, F82, F95, F99 in particular).

## Not applied

None.

## For OS

None (the flag file lists none).

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 39 | 77 | 116 |
| Applied | 39 | 77 | 116 |
| Not applied | 0 | 0 | 0 |

## numbers_de

`python -I translations/de/tools/numbers_de.py ch24` (from the repository root): all ten files "ok"
(ch24_01 147 `\val`, ch24_01_practice 22, ch24_01_solutions 150, ch24_02 119, ch24_02_practice 29,
ch24_02_solutions 148, ch24_03 104, ch24_03_practice 32, ch24_03_solutions 119, ch24_opener 1);
"numbers_de: 10 file(s), 0 with problems".

Files changed: `translations/de/src/ch24_opener.tex`, `ch24_01*.tex`, `ch24_02*.tex`, `ch24_03*.tex` (ten files,
LF kept). Nothing else touched; nothing committed.

## Build and gate (chapter lead, 2026-11-24)

- `.\build_de.ps1 -Chapters 24 -Job de_flu_ch24`, then `.\gate_de.ps1 -Chapters 24 -Job de_flu_ch24`: build without errors, no LaTeX fix needed; **GATE PASSED**.
- veraPDF PDF/UA-2 PASS, /Lang de-DE; axe-core 44 runs, 0 violations; reflow FAIL 0, OVERHANG 0, OK-SCROLL 3; numbers_de 0 problems; English fallbacks 0.
- Pages: 21 (last gated build of this chapter: 21).
