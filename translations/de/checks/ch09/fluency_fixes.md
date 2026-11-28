# Fluency fixes, Chapter 9 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences in step 2 of
  `translations/de/agents/fluency_run_brief.md`, prompt version 1)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch09/fluency_flags.md` (F1–F118: 33 should-fix, 85 suggestions; no flag marked
  "for OS"); `translations/de/checks/ch10/fluency_sample_os.md` (OS's pronoun lesson); English `book/src/ch09*.tex`
- Method: each flag read in context in the German file and, where the proposal reorders or rewords, against the
  English. A Python script parsed the flag file, checked every Now for exactly one occurrence in its file (all files
  LF; line endings preserved), checked for overlaps (none: no Now inside another flag's Now or Proposed, no
  overlapping regions), replaced Now by Proposed for every flag except the one withheld, and reported each flag.
  A second script compared each edited file with its copy from before the run. Today's uncommitted edits by another
  agent in `ch09_02.tex` and `ch09_03.tex` were kept; no flag's Now fell inside them, and all 118 Now strings were
  still present.

## Result

117 of 118 flags applied (33 of 33 should-fix, 84 of 85 suggestions); 1 not applied.

Exceptions of the brief:

- (a) Now no longer in the file: none (all 118 found exactly once).
- (b) Proposed leaves a two-way relative pronoun: none withheld. Every relative clause that a proposal writes or
  rewrites was checked. Two rewritten clauses keep an antecedent that can be either of two feminine nouns, with the
  same meaning either way, as in the current text and the English (F91 Standardzellspannung/Zelle; F92
  Frage/Geschwindigkeit; F92 also removes the subject/object reading of the current "die die Thermodynamik").
  Two proposals keep, untouched, a short "die … die/eine" clause whose sense settles the reading (F24, F35); the
  checker leaves these unflagged on purpose.
- (c) Change to `\val`, `\SI`, label, `\ref`, `\term` or a number: none. Verified by script per edited file:
  multisets of `\val`, `\SI`, `\ref`, `\eqref`, `\label`, `\term`, `\index`, `\engl`, `\opchemterm` unchanged;
  digits unchanged; `$` counts unchanged; braces unchanged. The only count change is intended: balanced
  parentheses added where flags put a value, formula or example in parentheses (F30, F53, F63, F71, F75, F76, F81,
  F87, F101, F113): ch09_01 +1, ch09_02 +2, ch09_02_practice +1, ch09_02_solutions +4, ch09_03 +2,
  ch09_03_practice +1 pairs.
- (d) Changes what the sentence says: F104 (not applied). Its proposal moves "der Nernst-Steigung aus
  Abschnitt 9.2" directly after "ein zehnfaches Verhältnis", where it reads first as a genitive ("a tenfold ratio of
  the Nernst slope corresponds: to a voltage of …"); the intended dative is reached only after the colon. The
  checker also raised this sentence for OS (For OS, point 2: the English apposition covers both values although 9.2
  defines the slope for $z=1$). The current text stays.

F102: the checker's "ungrammatical" refers to the current text ("…; dessen drei Elektronen pro Atom es zur
leichtesten Anode … machen."), not the proposal, which is a correct main clause; applied.

Files edited: `ch09_01.tex`, `ch09_01_practice.tex`, `ch09_01_solutions.tex`, `ch09_02.tex`,
`ch09_02_practice.tex`, `ch09_02_solutions.tex`, `ch09_03.tex`, `ch09_03_practice.tex`, `ch09_03_solutions.tex`.
Not edited: `ch09_opener.tex` (no flags), `translations/de/strings/` (no flag names a string).

## Flags

| Flag | File | Severity | Pattern | Status | Note |
| --- | --- | --- | --- | --- | --- |
| F1 | ch09_01.tex | suggestion | A | applied |  |
| F2 | ch09_01.tex | suggestion | B | applied |  |
| F3 | ch09_01.tex | suggestion | G | applied |  |
| F4 | ch09_01.tex | should-fix | A | applied |  |
| F5 | ch09_01.tex | suggestion | B | applied |  |
| F6 | ch09_01.tex | suggestion | B | applied |  |
| F7 | ch09_01.tex | suggestion | D | applied |  |
| F8 | ch09_01.tex | suggestion | B | applied |  |
| F9 | ch09_01.tex | suggestion | C | applied |  |
| F10 | ch09_01.tex | suggestion | A | applied |  |
| F11 | ch09_01.tex | should-fix | B | applied |  |
| F12 | ch09_01.tex | suggestion | E | applied |  |
| F13 | ch09_01.tex | should-fix | C | applied |  |
| F14 | ch09_01.tex | suggestion | B | applied |  |
| F15 | ch09_01.tex | suggestion | B | applied |  |
| F16 | ch09_01.tex | should-fix | B | applied |  |
| F17 | ch09_01.tex | suggestion | B | applied |  |
| F18 | ch09_01.tex | suggestion | C | applied |  |
| F19 | ch09_01.tex | suggestion | C | applied |  |
| F20 | ch09_01.tex | suggestion | B | applied |  |
| F21 | ch09_01.tex | should-fix | A | applied |  |
| F22 | ch09_01.tex | should-fix | G | applied |  |
| F23 | ch09_01.tex | suggestion | B | applied |  |
| F24 | ch09_01.tex | should-fix | A | applied | applied; the unchanged clause "die kleinste Spannung, die eine Elektrolyse antreiben kann" is untouched by the flag |
| F25 | ch09_01.tex | suggestion | C | applied |  |
| F26 | ch09_01.tex | suggestion | D | applied |  |
| F27 | ch09_01.tex | suggestion | B | applied |  |
| F28 | ch09_01.tex | should-fix | B | applied |  |
| F29 | ch09_01.tex | suggestion | B | applied |  |
| F30 | ch09_01.tex | should-fix | B | applied |  |
| F31 | ch09_01_practice.tex | suggestion | B | applied |  |
| F32 | ch09_01_practice.tex | suggestion | E | applied |  |
| F33 | ch09_01_practice.tex | suggestion | B | applied |  |
| F34 | ch09_01_practice.tex | suggestion | E | applied |  |
| F35 | ch09_01_solutions.tex | suggestion | B | applied | applied; the unchanged "die größte, die die Reaktion liefern kann" is untouched by the flag |
| F36 | ch09_01_solutions.tex | should-fix | B | applied |  |
| F37 | ch09_01_solutions.tex | suggestion | E | applied |  |
| F38 | ch09_02.tex | should-fix | A | applied |  |
| F39 | ch09_02.tex | suggestion | E | applied |  |
| F40 | ch09_02.tex | suggestion | B | applied |  |
| F41 | ch09_02.tex | should-fix | B | applied |  |
| F42 | ch09_02.tex | suggestion | C | applied |  |
| F43 | ch09_02.tex | suggestion | B | applied |  |
| F44 | ch09_02.tex | suggestion | E | applied |  |
| F45 | ch09_02.tex | should-fix | B | applied |  |
| F46 | ch09_02.tex | should-fix | C | applied |  |
| F47 | ch09_02.tex | suggestion | B | applied |  |
| F48 | ch09_02.tex | suggestion | D | applied |  |
| F49 | ch09_02.tex | suggestion | B | applied |  |
| F50 | ch09_02.tex | suggestion | G | applied |  |
| F51 | ch09_02.tex | suggestion | B | applied |  |
| F52 | ch09_02.tex | suggestion | A | applied |  |
| F53 | ch09_02.tex | suggestion | B | applied |  |
| F54 | ch09_02.tex | suggestion | C | applied |  |
| F55 | ch09_02.tex | suggestion | A | applied |  |
| F56 | ch09_02.tex | should-fix | D | applied |  |
| F57 | ch09_02.tex | suggestion | B | applied |  |
| F58 | ch09_02.tex | suggestion | B | applied |  |
| F59 | ch09_02.tex | suggestion | E | applied |  |
| F60 | ch09_02.tex | should-fix | C | applied |  |
| F61 | ch09_02.tex | suggestion | F | applied |  |
| F62 | ch09_02.tex | should-fix | B | applied |  |
| F63 | ch09_02.tex | suggestion | B | applied |  |
| F64 | ch09_02.tex | should-fix | E | applied |  |
| F65 | ch09_02.tex | suggestion | B | applied |  |
| F66 | ch09_02.tex | suggestion | B | applied |  |
| F67 | ch09_02.tex | suggestion | F | applied |  |
| F68 | ch09_02_practice.tex | suggestion | C | applied |  |
| F69 | ch09_02_practice.tex | suggestion | D | applied |  |
| F70 | ch09_02_practice.tex | suggestion | E | applied |  |
| F71 | ch09_02_practice.tex | should-fix | C | applied |  |
| F72 | ch09_02_practice.tex | suggestion | B | applied |  |
| F73 | ch09_02_practice.tex | should-fix | D | applied |  |
| F74 | ch09_02_practice.tex | suggestion | B | applied |  |
| F75 | ch09_02_solutions.tex | suggestion | B | applied |  |
| F76 | ch09_02_solutions.tex | suggestion | B | applied |  |
| F77 | ch09_02_solutions.tex | suggestion | A | applied |  |
| F78 | ch09_02_solutions.tex | suggestion | A | applied |  |
| F79 | ch09_02_solutions.tex | suggestion | B | applied |  |
| F80 | ch09_02_solutions.tex | suggestion | F | applied |  |
| F81 | ch09_02_solutions.tex | suggestion | D | applied |  |
| F82 | ch09_03.tex | suggestion | B | applied |  |
| F83 | ch09_03.tex | suggestion | B | applied |  |
| F84 | ch09_03.tex | suggestion | A | applied | applied; matches the English (the nerve cell's potential); see the checker's For OS point 1 |
| F85 | ch09_03.tex | should-fix | B | applied |  |
| F86 | ch09_03.tex | suggestion | D | applied |  |
| F87 | ch09_03.tex | suggestion | B | applied |  |
| F88 | ch09_03.tex | suggestion | D | applied |  |
| F89 | ch09_03.tex | suggestion | B | applied |  |
| F90 | ch09_03.tex | suggestion | B | applied |  |
| F91 | ch09_03.tex | suggestion | B | applied | applied; "die wir unten … berechnen" can attach to Standardzellspannung or Zelle, as in the current text and the English; both readings say the same |
| F92 | ch09_03.tex | should-fix | B | applied | applied; "über die" can attach to Frage or Geschwindigkeit; both readings say the same, and the subject/object ambiguity of the current text is gone |
| F93 | ch09_03.tex | should-fix | E | applied |  |
| F94 | ch09_03.tex | should-fix | E | applied |  |
| F95 | ch09_03.tex | should-fix | B | applied |  |
| F96 | ch09_03.tex | suggestion | E | applied |  |
| F97 | ch09_03.tex | suggestion | B | applied |  |
| F98 | ch09_03.tex | suggestion | E | applied |  |
| F99 | ch09_03.tex | suggestion | A | applied |  |
| F100 | ch09_03.tex | suggestion | C | applied |  |
| F101 | ch09_03.tex | should-fix | C | applied |  |
| F102 | ch09_03.tex | should-fix | C | applied | applied; the current text is the ungrammatical one (main clause beginning with "dessen"); the proposal is grammatical |
| F103 | ch09_03.tex | suggestion | B | applied |  |
| F104 | ch09_03.tex | suggestion | E | not applied | not applied (d): the proposal makes "ein zehnfaches Verhältnis der Nernst-Steigung" readable as a genitive ("a tenfold ratio of the Nernst slope"), which changes the statement; the checker also raised this sentence for OS (point 2) |
| F105 | ch09_03.tex | should-fix | C | applied |  |
| F106 | ch09_03.tex | suggestion | G | applied |  |
| F107 | ch09_03_practice.tex | should-fix | B | applied |  |
| F108 | ch09_03_practice.tex | suggestion | C | applied |  |
| F109 | ch09_03_practice.tex | suggestion | B | applied |  |
| F110 | ch09_03_practice.tex | suggestion | E | applied |  |
| F111 | ch09_03_practice.tex | suggestion | B | applied |  |
| F112 | ch09_03_practice.tex | should-fix | B | applied |  |
| F113 | ch09_03_practice.tex | suggestion | B | applied |  |
| F114 | ch09_03_practice.tex | should-fix | E | applied |  |
| F115 | ch09_03_solutions.tex | suggestion | B | applied |  |
| F116 | ch09_03_solutions.tex | should-fix | C | applied |  |
| F117 | ch09_03_solutions.tex | suggestion | B | applied |  |
| F118 | ch09_03_solutions.tex | should-fix | C | applied |  |

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 33 | 85 | 118 |
| Applied | 33 | 84 | 117 |
| Not applied | 0 | 1 | 1 |

## numbers_de

`python -I tools/numbers_de.py ch09` (from `translations/de`, after the edits): "numbers_de: 10 file(s), 0 with
problems".

## Build and gate

By the chapter lead, 2026-11-24 12:27–12:34 ET, job `de_flu_ch09` (`.\build_de.ps1 -Chapters 9 -Job de_flu_ch09`, then `.\gate_de.ps1`):

- Build: print and HTML without errors; 0 English fallbacks; German pass of the HTML 0 problems; overfull boxes 0.
- **GATE PASSED**: veraPDF PDF/UA-2 PASS; axe-core 44 runs, 0 violations, 0 pages wider than 320 px; reflow 11 pages, FAIL 0, OVERHANG 0, OK-SCROLL 2; numbers_de 10 files, 0 with problems.
- Pages: 22, against 22 in the last gated build of the chapter, de21b_ch09 (2026-11-24, the number-heavy set).
