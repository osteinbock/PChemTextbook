# Fluency fixes, Chapter 21 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences of
  `translations/de/agents/fluency_run_brief.md`)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch21/fluency_flags.md` (125 F-flags: 41 should-fix, 84 suggestions; a "For OS"
  section naming F9, F52, F63, F87, F89, F91, F95)
- Started after `translations/de/checks/decisions_2026-11-24.md` ended with DONE. The decisions agent's change in
  `ch21_02.tex` (table head "Lineare Funktionen, Rotationen", `\tabcolsep`) is untouched; no flag overlaps it.
- Method: a Python script parsed the flags, confirmed that every **Now** occurs exactly once in its file, that no two
  Now spans overlap, and that Now and Proposed hold the same `\val`, `\SI`, `\ref`, `\eqref`, `\label`, `\term`,
  `\num`, `\engl` tokens, the same digits and the same number of `$` (all 125 identical). It then replaced Now with
  Proposed, keeping each file's line endings (`ch21_01_practice.tex` CRLF, the others LF) and UTF-8 without BOM.
  Before applying, each flag was read in context and checked against the brief's exceptions (a)–(d), and the
  rewordings that reorder or restate (F6, F29, F38, F46, F67, F72, F74, F81, F86, F101, F116, F118, F120) against
  the English in `book/src/ch21_*.tex`.
- Not built or gated (the chapter lead runs the build and gate).

## Not applied (7, all "for OS")

The checker's "For OS" section names these flags; the brief says flags listed "for OS" are not applied (as in the
fluency fixes of Chapters 13, 15, 17, 26 and 27).

| Flag | Where | Severity | Reason |
| --- | --- | --- | --- |
| F9 | ch21_01.tex:39 | suggestion | For OS item 2: "scheint leer" becomes "scheint nichts zu bewirken", a shift from the image to its meaning |
| F52 | ch21_01.tex:355–358 | suggestion | For OS item 3: reads the English "there" as "in dieser Ebene" |
| F63 | ch21_01_solutions.tex:106–107 | suggestion | For OS item 1: "wie Bruchteile einer Umdrehung" against a plainer "addieren sich die Drehwinkel" |
| F87 | ch21_02.tex:439–440 | should-fix | For OS item 4: "die Ebene durch die x-Achse" (or "in der die x-Achse liegt") |
| F89 | ch21_02_practice.tex:18–19 | should-fix | For OS item 4, same choice |
| F91 | ch21_02_practice.tex:56–59 | should-fix | For OS item 4, same choice (the flag also changes "x und y" to "x mit y" and moves "auf") |
| F95 | ch21_02_solutions.tex:140 | should-fix | For OS item 4, same choice |

F87, F89, F91 and F95 remove a "die die" relative pronoun that can be read as subject or object ("die Ebene, die
die x-Achse enthält"); the checker's choice of wording is all that waits for OS. They should change together.

Not applied for (a) Now text gone: 0; (b) ambiguous relative pronoun left: 0; (c) `\val`, `\SI`, label, `\ref`,
`\term` or number changed: 0; (d) meaning changed: 0.

## Applied (118)

All found exactly once and replaced as written.

- ch21_opener.tex: F1, F2
- ch21_01.tex: F3–F8, F10–F51
- ch21_01_practice.tex: F53
- ch21_01_solutions.tex: F54–F62, F64, F65
- ch21_02.tex: F66–F86
- ch21_02_practice.tex: F88, F90
- ch21_02_solutions.tex: F92–F94, F96–F98
- ch21_03.tex: F99–F120
- ch21_03_practice.tex: F121, F122
- ch21_03_solutions.tex: F123–F125

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 41 | 84 | 125 |
| Applied | 37 | 81 | 118 |
| Not applied, for OS | 4 (F87, F89, F91, F95) | 3 (F9, F52, F63) | 7 |
| Not applied, (a)–(d) | 0 | 0 | 0 |

Files edited: `ch21_opener.tex`, `ch21_01.tex`, `ch21_01_practice.tex`, `ch21_01_solutions.tex`, `ch21_02.tex`,
`ch21_02_practice.tex`, `ch21_02_solutions.tex`, `ch21_03.tex`, `ch21_03_practice.tex`, `ch21_03_solutions.tex`
(208 insertions, 209 deletions, including the decisions agent's three lines in `ch21_02.tex`). No strings file.

## numbers_de

`python -I translations/de/tools/numbers_de.py ch21`: all ten files ok (`\val` counts 55, 2, 62, 155, 12, 222, 106,
12, 115, 3); "numbers_de: 10 file(s), 0 with problems".

## Build and gate (chapter lead, 2026-11-24)

- `.\build_de.ps1 -Chapters 21 -Job de_flu_ch21`, then `.\gate_de.ps1 -Chapters 21 -Job de_flu_ch21`: build without errors, no LaTeX fix needed; **GATE PASSED**.
- veraPDF PDF/UA-2 PASS, /Lang de-DE; axe-core 44 runs, 0 violations; reflow FAIL 0, OVERHANG 1, OK-SCROLL 2; numbers_de 0 problems; English fallbacks 0.
- Pages: 22 (last gated build of this chapter: 22).
