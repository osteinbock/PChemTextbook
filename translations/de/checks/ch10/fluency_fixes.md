# Fluency fixes, Chapter 10 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences in step 2 of
  `translations/de/agents/fluency_run_brief.md`)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch10/fluency_flags.md` (pilot, 114 F-flags: 59 should-fix, 55 suggestions);
  `translations/de/checks/ch10/fluency_sample_os.md` (OS: F35 rewritten, F98 rejected)
- Method: a Python script parsed the 114 flags, matched each Now exactly once in its file (LF in most files, CRLF
  kept in `ch10_04.tex`, `ch10_04_practice.tex`, `ch10_04_solutions.tex` and `ch10_opener.tex`), checked for
  overlapping flags (none: no Now inside another flag's Now or Proposed, no overlapping spans) and replaced Now with
  Proposed. Every flag was read in context first; proposals with relative pronouns, reordered conditions or new
  connectives were checked against the English in `book/src/ch10*.tex`. A second script compared each edited file
  with its state before the run: multisets of `\val`, `\SI`, `\ref`, `\eqref`, `\label`, `\term` arguments, digits and
  `$` counts. `ch10_04.tex` carried another agent's uncommitted edits of today (the NO + O3 study sentence and a
  `\pm\nobreak`); both are kept.

## Result

- Applied: 111 of 114 (F35 in OS's wording). Not applied: 3.
- Exception (a), Now text gone: F87 (the passage was rewritten today; the rewrite already fixes what the flag names).
- Exception (b), ambiguous relative pronoun: F22.
- Exception (c), macro or number changed: none. The check found two deliberate differences: `ch10_03.tex` gains two
  digits 9 (F69 names "Technetium-99m" where the text had "es"; a nuclide name, not a value), and `ch10_04.tex` gains
  two `$` (F81 adds "$A$" before "auflösen"). All `\val`, `\SI`, `\ref`, `\eqref`, `\label` and `\term` multisets are
  unchanged in all 14 edited files.
- Exception (d), meaning changed: none found.
- Not applied by OS's decision: F98.
- Pronoun notes (rule (b) read closely): F23 keeps the file's "die das Experiment beobachtet" and F79 turns "die die
  Reaktion hätte" into "welche die Reaktion hätte"; both are case-ambiguous in form, but the second reading makes no
  sense, unlike F98, where both readings were plausible. Applied. F68, F69 and F113 were checked the same way.
- Files edited: all 16 `src/ch10*.tex` except `ch10_01_solutions.tex` and `ch10_03_solutions.tex` (no flags).
  No strings file named by any flag.

## Flags

| Flag | Where | Severity | Pattern | Status |
| --- | --- | --- | --- | --- |
| F1 | ch10_opener.tex:4–7 | suggestion | A | applied |
| F2 | ch10_opener.tex:13 | suggestion | D | applied |
| F3 | ch10_01.tex:5–8 | should-fix | B | applied |
| F4 | ch10_01.tex:9–11 | should-fix | B | applied |
| F5 | ch10_01.tex:16–19 | should-fix | A | applied |
| F6 | ch10_01.tex:96 | suggestion | E | applied |
| F7 | ch10_01.tex:107–108 | suggestion | B | applied |
| F8 | ch10_01.tex:117 | should-fix | B | applied |
| F9 | ch10_01.tex:124 | suggestion | B | applied |
| F10 | ch10_01.tex:142–146 | should-fix | G | applied |
| F11 | ch10_01.tex:150–152 | should-fix | C | applied |
| F12 | ch10_01.tex:154 | suggestion | E | applied |
| F13 | ch10_01.tex:181–182 | suggestion | D | applied |
| F14 | ch10_01.tex:205–208 | suggestion | B | applied |
| F15 | ch10_01.tex:223–225 | should-fix | B | applied |
| F16 | ch10_01.tex:226 | suggestion | D | applied |
| F17 | ch10_01.tex:247–249 | should-fix | B | applied |
| F18 | ch10_01.tex:256–257 | should-fix | E | applied |
| F19 | ch10_01.tex:296 | suggestion | B | applied |
| F20 | ch10_01.tex:321–323 | should-fix | E | applied |
| F21 | ch10_01.tex:352–354 | suggestion | B | applied |
| F22 | ch10_01.tex:365–367 | suggestion | B | not applied, (b): the new relative clause "auf einer eigenen Geraden, die … hat und die für Sauerstoff …" can point to "Reihe" or "Gerade", and the second "die" reads as an article |
| F23 | ch10_01.tex:402–404 | should-fix | B | applied; "die das Experiment beobachtet" is unchanged from the file (case-ambiguous, only one reading makes sense) |
| F24 | ch10_01.tex:410–412 | should-fix | C | applied |
| F25 | ch10_01.tex:415–417 | should-fix | B | applied |
| F26 | ch10_01.tex:430–433 | should-fix | B | applied |
| F27 | ch10_01_practice.tex:42–45 | should-fix | B | applied |
| F28 | ch10_01_practice.tex:75–76 | should-fix | B | applied |
| F29 | ch10_01_practice.tex:88–90 | suggestion | B | applied |
| F30 | ch10_02.tex:5 | suggestion | A | applied |
| F31 | ch10_02.tex:13 | suggestion | D | applied |
| F32 | ch10_02.tex:19 | suggestion | B | applied |
| F33 | ch10_02.tex:55–57 | suggestion | G | applied |
| F34 | ch10_02.tex:98–99 | should-fix | A | applied |
| F35 | ch10_02.tex:105–106 | should-fix | B | applied as OS rewrote it (fluency_sample_os.md), not the pilot's proposal |
| F36 | ch10_02.tex:123–124 | should-fix | B | applied |
| F37 | ch10_02.tex:161 | suggestion | B | applied |
| F38 | ch10_02.tex:176 | suggestion | B | applied |
| F39 | ch10_02.tex:184–186 | suggestion | A | applied |
| F40 | ch10_02.tex:313 | suggestion | B | applied |
| F41 | ch10_02.tex:327–330 | should-fix | B | applied |
| F42 | ch10_02.tex:348–351 | should-fix | B | applied |
| F43 | ch10_02.tex:387–388 | suggestion | B | applied |
| F44 | ch10_02.tex:423 | suggestion | B | applied |
| F45 | ch10_02.tex:462–463 | should-fix | B | applied |
| F46 | ch10_02.tex:491–492 | should-fix | B | applied |
| F47 | ch10_02_practice.tex:27–29 | should-fix | C | applied |
| F48 | ch10_02_practice.tex:65–67 | should-fix | B | applied |
| F49 | ch10_02_solutions.tex:65–67 | should-fix | E | applied |
| F50 | ch10_02_solutions.tex:71–72 | suggestion | B | applied |
| F51 | ch10_02_solutions.tex:101–102 | suggestion | D | applied |
| F52 | ch10_03.tex:6 | suggestion | A | applied |
| F53 | ch10_03.tex:9–10 | should-fix | B | applied |
| F54 | ch10_03.tex:18–20 | should-fix | A | applied |
| F55 | ch10_03.tex:60–61 | suggestion | B | applied |
| F56 | ch10_03.tex:68–70 | suggestion | E | applied |
| F57 | ch10_03.tex:163–165 | should-fix | B | applied |
| F58 | ch10_03.tex:173–175 | should-fix | B | applied |
| F59 | ch10_03.tex:206 | suggestion | C | applied |
| F60 | ch10_03.tex:211–213 | suggestion | B | applied |
| F61 | ch10_03.tex:219 | suggestion | A | applied |
| F62 | ch10_03.tex:280–283 | should-fix | B | applied |
| F63 | ch10_03.tex:303–304 | should-fix | A | applied |
| F64 | ch10_03.tex:318 | suggestion | G | applied |
| F65 | ch10_03.tex:322–323 | should-fix | A | applied |
| F66 | ch10_03.tex:365–366 | should-fix | E | applied |
| F67 | ch10_03.tex:377–378 | should-fix | B | applied |
| F68 | ch10_03.tex:388–390 | should-fix | C | applied |
| F69 | ch10_03.tex:400–401 | should-fix | B | applied; "es" becomes "Technetium-99m" (a nuclide name: two digits 9 added, no value) |
| F70 | ch10_03.tex:499 | should-fix | B | applied |
| F71 | ch10_03.tex:510 | suggestion | B | applied |
| F72 | ch10_03_practice.tex:10–12 | suggestion | D | applied |
| F73 | ch10_03_practice.tex:52–57 | should-fix | E | applied |
| F74 | ch10_03_practice.tex:64–66 | suggestion | B | applied |
| F75 | ch10_03_practice.tex:75 | should-fix | B | applied |
| F76 | ch10_04.tex:11–12 | suggestion | A | applied |
| F77 | ch10_04.tex:18 | suggestion | B | applied |
| F78 | ch10_04.tex:37–38 | suggestion | B | applied |
| F79 | ch10_04.tex:49–50 | should-fix | B | applied; "welche die Reaktion hätte" is case-ambiguous, but the object reading is nonsense |
| F80 | ch10_04.tex:105–106 | suggestion | B | applied |
| F81 | ch10_04.tex:182–185 | should-fix | E | applied; adds "$A$" (two $), as the flag intends |
| F82 | ch10_04.tex:206–208 | suggestion | B | applied |
| F83 | ch10_04.tex:268–271 | should-fix | B | applied |
| F84 | ch10_04.tex:287–289 | should-fix | D | applied |
| F85 | ch10_04.tex:446–447 | suggestion | B | applied |
| F86 | ch10_04.tex:450–451 | suggestion | C | applied |
| F87 | ch10_04.tex:459–463 | should-fix | E | not applied, (a): Now text gone; another agent rewrote the NO + O3 study sentence today ("Eine Studie, deren Messungen bis …"), which already removes the three-temperature list; no equivalent passage remains |
| F88 | ch10_04.tex:492–494 | should-fix | C | applied |
| F89 | ch10_04_practice.tex:84–86 | suggestion | B | applied |
| F90 | ch10_04_solutions.tex:23–26 | suggestion | B | applied |
| F91 | ch10_04_solutions.tex:48–50 | suggestion | G | applied |
| F92 | ch10_05.tex:47–48 | suggestion | A | applied |
| F93 | ch10_05.tex:59–60 | suggestion | B | applied |
| F94 | ch10_05.tex:78–81 | should-fix | B | applied |
| F95 | ch10_05.tex:136–137 | should-fix | C | applied |
| F96 | ch10_05.tex:153–155 | should-fix | G | applied |
| F97 | ch10_05.tex:195–196 | suggestion | B | applied |
| F98 | ch10_05.tex:198–199 | suggestion | F | not applied: OS rejected it ("now is better", fluency_sample_os.md) |
| F99 | ch10_05.tex:201 | suggestion | B | applied |
| F100 | ch10_05.tex:223–227 | should-fix | B | applied |
| F101 | ch10_05.tex:250–252 | should-fix | B | applied |
| F102 | ch10_05.tex:254–255 | should-fix | E | applied |
| F103 | ch10_05.tex:280–281 | should-fix | B | applied |
| F104 | ch10_05.tex:289–290 | suggestion | C | applied |
| F105 | ch10_05.tex:356–357 | suggestion | F | applied |
| F106 | ch10_05.tex:449–450 | suggestion | E | applied |
| F107 | ch10_05.tex:451 | suggestion | B | applied |
| F108 | ch10_05_practice.tex:53–58 | should-fix | E | applied |
| F109 | ch10_05_practice.tex:74–77 | suggestion | E | applied |
| F110 | ch10_05_solutions.tex:50–54 | should-fix | C | applied |
| F111 | ch10_05_solutions.tex:91 | should-fix | E | applied |
| F112 | ch10_05_solutions.tex:99–102 | should-fix | B | applied |
| F113 | ch10_05_solutions.tex:117–119 | should-fix | C | applied |
| F114 | ch10_05_solutions.tex:155–157 | should-fix | B | applied |

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 59 | 55 | 114 |
| Applied | 58 | 53 | 111 |
| Not applied | 1 (F87) | 2 (F22, F98) | 3 |

## numbers_de

`python -I tools/numbers_de.py ch10` (from `translations/de`): 16 file(s), 0 with problems.

## Build and gate

By the chapter lead, 2026-11-24 12:34–12:45 ET, job `de_flu_ch10` (`.\build_de.ps1 -Chapters 10 -Job de_flu_ch10`, then `.\gate_de.ps1`):

- Build: print and HTML without errors; 0 English fallbacks; German pass of the HTML 0 problems; overfull boxes 0.
- **GATE PASSED**: veraPDF PDF/UA-2 PASS; axe-core 52 runs, 0 violations, 0 pages wider than 320 px; reflow 13 pages, FAIL 0, OVERHANG 0, OK-SCROLL 8; numbers_de 16 files, 0 with problems.
- Pages: 37, against 36 in the last gated build of the chapter, de21b_ch10 (2026-11-24, the number-heavy set).
