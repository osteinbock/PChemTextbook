# Fluency fixes, Chapter 20 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2) with the differences of
  `translations/de/agents/fluency_run_brief.md` (prompt version 1, 2026-11-24)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch20/fluency_flags.md` (F1–F166: 57 should-fix, 109 suggestions; "For OS": none)
- Method: a Python script parsed every flag's Now and Proposed blocks, confirmed each Now occurs exactly once in its
  file, compared the `\val`, `\SI`, `\ref`, `\eqref`, `\label`, `\term`, `\engl` and `\texttt` macros and the digits of
  Now and Proposed, and replaced the text in sequence. Files were read and written as UTF-8 with their CRLF line
  endings kept (every line of all 13 files still ends in CRLF). Each flag was read in context and checked against
  `book/src/ch20_*.tex`. No build or gate (the chapter lead runs them).
- Files changed: `translations/de/src/ch20_opener.tex`, `ch20_01.tex` … `ch20_04.tex`, `ch20_0N_practice.tex`,
  `ch20_0N_solutions.tex` (all 13). No strings file was named by a flag. `ch20_04.tex` already carried uncommitted
  edits from earlier today; the flags quoted it as found, and those edits were left as they were.

## Applied (164)

Should-fix (56): F2, F6, F10, F16, F21, F24, F27, F29, F31, F32, F33, F37, F38, F40, F43, F50, F56, F60, F64, F69,
F71, F73, F76, F83, F84, F86, F89, F90, F96, F97, F98, F100, F101, F103, F104, F115, F119, F120, F125, F126, F130,
F134, F135, F137, F138, F143, F145, F146, F149, F150, F153, F158, F160, F161, F163, F165.

Suggestions (108): F1, F3, F4, F5, F7, F8, F9, F11, F12, F13, F14, F15, F17, F18, F19, F20, F23, F25, F26, F28, F30,
F34, F35, F36, F39, F41, F42, F44, F45, F46, F47, F48, F49, F51, F52, F53, F55, F57, F58, F59, F61, F62, F63, F65,
F66, F67, F68, F70, F72, F74, F75, F77, F78, F79, F80, F81, F82, F85, F87, F88, F91, F92, F93, F94, F95, F99, F102,
F105, F106, F107, F108, F109, F110, F111, F112, F113, F114, F116, F117, F118, F121, F122, F123, F124, F127, F128,
F129, F131, F132, F133, F136, F139, F140, F141, F142, F144, F147, F148, F151, F152, F154, F155, F156, F157, F159,
F162, F164, F166.

Every Now was found once; no flag was already applied. The only digit differences between Now and Proposed are the
method names "B3LYP" (F136) and "MP2" (F148), which replace a pronoun; no number, `\val`, `\SI`, `\ref` or `\term`
changed.

## Not applied (2)

- **F54** (should-fix, ch20_02.tex:229–230), reason (b). The Proposed "aus der mittleren Bindung zwischen den Atomen
  2 und 3, die bei zwei getrennten Doppelbindungen ohne $\pi$-Bindung bliebe" puts the relative pronoun "die" right
  after the plural "Atomen 2 und 3"; it can point to the atoms or to the bond until the singular verb "bliebe" at the
  end, the pattern OS rejected in the Chapter 10 pilot ("eine Kette …, die Cl und ClO … tragen"). The original
  sentence stays; a rewrite with a main clause would fix both faults, for example "Sie stammt aus der mittleren
  Bindung zwischen den Atomen 2 und 3; bei zwei getrennten Doppelbindungen bliebe diese Bindung ohne
  $\pi$-Bindung."
- **F22** (suggestion, ch20_01.tex:209–210), reason (d). The English defines the s character as "the fraction of the
  2s orbital it contains"; the Proposed "also einen beliebigen Anteil des 2s-Orbitals" drops "den es enthält", which
  carries that definition, and repeats "beliebigen" from the line before.

## For OS

None (the flag file lists none).

## Counts

| | flagged | applied | not applied |
| --- | --- | --- | --- |
| should-fix | 57 | 56 | 1 (F54) |
| suggestion | 109 | 108 | 1 (F22) |
| **total** | **166** | **164** | **2** |

## numbers_de

`python -I translations/de/tools/numbers_de.py ch20` after applying: "numbers_de: 13 file(s), 0 with problems"
(every file ok; `\val` counts 1–194 per file).

## Build and gate (chapter lead, 2026-11-24)

- `.\build_de.ps1 -Chapters 20 -Job de_flu_ch20`, then `.\gate_de.ps1 -Chapters 20 -Job de_flu_ch20`: build without errors, no LaTeX fix needed; **GATE PASSED**.
- veraPDF PDF/UA-2 PASS, /Lang de-DE; axe-core 48 runs, 0 violations; reflow FAIL 0, OVERHANG 0, OK-SCROLL 9; numbers_de 0 problems; English fallbacks 0.
- Pages: 30 (last gated build of this chapter: 30).
