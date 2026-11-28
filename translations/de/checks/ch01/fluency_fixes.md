# Fluency fixes, Chapter 1 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the changes of
  `translations/de/agents/fluency_run_brief.md` (prompt version 1, 2026-11-24), step 2
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch01/fluency_flags.md` (F1–F94: 32 should-fix, 62 suggestions; none for OS)
- Decisions agent: `translations/de/checks/decisions_2026-11-24.md` ends with DONE; its only Chapter 1 row (Fig. 1.6
  label, `strings/ch01_03.py`, applied 2026-11-23) changed no Chapter 1 source and no flag touches it. Nothing undone.
- Sources were clean against HEAD before the run (`git status`: no change in `src/ch01*`).
- Method: a script parsed the 94 flags, checked that every Now occurs exactly once in its file and that every
  `\val`, `\SI`, `\si`, `\ref`, `\eqref`, `\term` and `\label` and every bare digit of Now reappears in Proposed,
  then replaced in file order. Each flag was first read in context and the doubtful ones against `book/src/ch01_*.tex`
  (F30 "its amount", F49 "of them", F75 "that of the solid curve", F80 "as all van der Waals gases do").
  No overlapping flags (adjacent pairs F4/F5, F6/F7, F12/F13, F14/F15, F18/F19, F26/F27, F28/F29, F30/F31,
  F52/F53, F54/F55, F56/F57, F72–F75, F83/F84 touch separate text).

## Result

| Flag | Where | Severity | Pattern | Result |
| --- | --- | --- | --- | --- |
| F1 | ch01_opener.tex:4 | suggestion | A | applied |
| F2 | ch01_01.tex:14 | suggestion | A | applied |
| F3 | ch01_01.tex:21–22 | suggestion | E | applied |
| F4 | ch01_01.tex:47 | suggestion | B | applied |
| F5 | ch01_01.tex:49–50 | should-fix | B | applied |
| F6 | ch01_01.tex:73–74 | should-fix | B | applied |
| F7 | ch01_01.tex:75 | suggestion | A | applied |
| F8 | ch01_01.tex:94 | suggestion | H | applied |
| F9 | ch01_01.tex:110 | suggestion | B | applied |
| F10 | ch01_01.tex:135 | should-fix | B | applied |
| F11 | ch01_01.tex:146 | suggestion | A | applied |
| F12 | ch01_01.tex:150 | should-fix | B | applied |
| F13 | ch01_01.tex:152 | suggestion | D | applied |
| F14 | ch01_01.tex:156 | suggestion | B | applied |
| F15 | ch01_01.tex:157–158 | should-fix | B | applied |
| F16 | ch01_01.tex:182 | suggestion | E | applied |
| F17 | ch01_01.tex:192 | suggestion | A | applied |
| F18 | ch01_01.tex:196–197 | suggestion | D | applied |
| F19 | ch01_01.tex:198–199 | suggestion | F | applied |
| F20 | ch01_01.tex:201 | suggestion | B | applied |
| F21 | ch01_01.tex:209–213 | suggestion | E | applied |
| F22 | ch01_01.tex:227 | suggestion | A | applied |
| F23 | ch01_01.tex:228–230 | should-fix | E | applied |
| F24 | ch01_01.tex:254–255 | should-fix | A | applied |
| F25 | ch01_01.tex:265 | suggestion | B | applied |
| F26 | ch01_01.tex:273 | suggestion | A | applied |
| F27 | ch01_01.tex:274 | should-fix | B | applied |
| F28 | ch01_01.tex:289 | suggestion | H | applied |
| F29 | ch01_01.tex:294 | suggestion | F | applied |
| F30 | ch01_01.tex:317 | should-fix | H | applied |
| F31 | ch01_01.tex:319–320 | should-fix | D | applied |
| F32 | ch01_01.tex:351–352 | suggestion | B | applied |
| F33 | ch01_01.tex:361 | suggestion | B | applied |
| F34 | ch01_02.tex:20 | suggestion | A | applied |
| F35 | ch01_02.tex:24–25 | suggestion | B | applied |
| F36 | ch01_02.tex:45 | suggestion | D | applied |
| F37 | ch01_02.tex:101 | suggestion | A | applied |
| F38 | ch01_02.tex:132 | suggestion | A | applied |
| F39 | ch01_02.tex:149 | should-fix | H | applied |
| F40 | ch01_02.tex:184–186 | should-fix | B | applied |
| F41 | ch01_02.tex:204 | suggestion | B | applied |
| F42 | ch01_02.tex:213 | suggestion | B | applied |
| F43 | ch01_02.tex:250–251 | should-fix | A | applied (see note 1) |
| F44 | ch01_02.tex:259–260 | should-fix | B | applied |
| F45 | ch01_02.tex:268 | suggestion | E | applied |
| F46 | ch01_02.tex:291–293 | should-fix | B | applied |
| F47 | ch01_02.tex:309 | suggestion | A | applied |
| F48 | ch01_02.tex:312–315 | should-fix | B | applied |
| F49 | ch01_02.tex:348 | suggestion | H | applied |
| F50 | ch01_02.tex:383 | suggestion | B | applied |
| F51 | ch01_02.tex:389–391 | should-fix | B | applied |
| F52 | ch01_02.tex:403 | suggestion | H | applied |
| F53 | ch01_02.tex:404–405 | suggestion | B | applied |
| F54 | ch01_02.tex:493 | should-fix | B | applied |
| F55 | ch01_02.tex:494 | suggestion | A | applied |
| F56 | ch01_02.tex:500 | suggestion | F | applied |
| F57 | ch01_02.tex:501 | suggestion | H | applied |
| F58 | ch01_03.tex:11–14 | should-fix | A | applied |
| F59 | ch01_03.tex:66 | should-fix | H | applied |
| F60 | ch01_03.tex:122–124 | suggestion | B | applied |
| F61 | ch01_03.tex:133–135 | should-fix | B | applied |
| F62 | ch01_03.tex:237–238 | suggestion | B | applied |
| F63 | ch01_03.tex:253 | suggestion | B | applied |
| F64 | ch01_03.tex:262–264 | should-fix | C | applied |
| F65 | ch01_03.tex:300 | suggestion | F | applied |
| F66 | ch01_04.tex:4 | suggestion | C | applied |
| F67 | ch01_04.tex:9–10 | suggestion | B | applied |
| F68 | ch01_04.tex:15–16 | suggestion | B | applied |
| F69 | ch01_04.tex:32–34 | should-fix | A | applied |
| F70 | ch01_04.tex:69–70 | suggestion | H | applied |
| F71 | ch01_04.tex:87–88 | should-fix | B | applied |
| F72 | ch01_04.tex:97–98 | should-fix | A | applied |
| F73 | ch01_04.tex:121–122 | should-fix | B | applied |
| F74 | ch01_04.tex:125–126 | should-fix | B | applied |
| F75 | ch01_04.tex:129–130 | should-fix | C | applied |
| F76 | ch01_04.tex:188 | should-fix | A | applied |
| F77 | ch01_04.tex:310–311 | should-fix | H | applied |
| F78 | ch01_04.tex:333–334 | suggestion | F | applied |
| F79 | ch01_04.tex:384–385 | suggestion | B | applied |
| F80 | ch01_04.tex:446–447 | suggestion | B | applied |
| F81 | ch01_04.tex:452–454 | should-fix | A | applied |
| F82 | ch01_04.tex:461–462 | suggestion | B | applied |
| F83 | ch01_04.tex:468 | suggestion | A | applied |
| F84 | ch01_04.tex:470–472 | should-fix | H | applied |
| F85 | ch01_02_practice.tex:9 | suggestion | D | applied |
| F86 | ch01_04_practice.tex:41–42 | suggestion | B | applied |
| F87 | ch01_04_practice.tex:48–49 | suggestion | B | applied |
| F88 | ch01_01_solutions.tex:74–75 | suggestion | B | applied |
| F89 | ch01_02_solutions.tex:81–82 | suggestion | B | applied |
| F90 | ch01_02_solutions.tex:91–93 | suggestion | B | applied |
| F91 | ch01_03_solutions.tex:54–55 | suggestion | B | applied |
| F92 | ch01_04_solutions.tex:8–9 | suggestion | E | applied |
| F93 | ch01_04_solutions.tex:42–43 | suggestion | B | applied |
| F94 | ch01_04_solutions.tex:51–52 | suggestion | D | applied |

## Counts

| | applied | not applied |
| --- | --- | --- |
| should-fix | 32 | 0 |
| suggestion | 62 | 0 |
| **total** | **94** | **0** |

No flag failed (a)–(d): every Now was found once; no Proposed changes a `\val`, `\SI`, label, `\ref`, `\term` or
number; none changes what the English says. Three proposals add math that is not a new number: F46 moves the formula
$\langle v\rangle=\int_0^\infty vf(v)\,\mathrm{d}v$ onto the term (one `$…$` pair fewer in 1.2), F63 writes the
measured value as `$Z=\val{s13-ex-Zm}$`, F90 as `$v_\mathrm{rms}=\SI{\val{s12-p2-he-vrms}}{…}$` (symbols from the
chapter).

Notes:

1. F43 keeps, unchanged from the Now text, the relative clause "Vorgänge, die schnelle Moleküle brauchen", in which
   "die" is grammatically either subject or object (both plural); the sense (processes need fast molecules) settles
   it. The proposal does not create it, so I applied the flag; the lead may want "Vorgänge, für die schnelle
   Moleküle nötig sind" if OS's pronoun rule is meant to cover pre-existing cases.
2. Line endings: the script first wrote LF; CRLF was restored for the eight files that were CRLF in HEAD, and
   `ch01_02.tex` (CRLF with two LF-only lines, 91–92) was rebuilt from HEAD with the same replacements, so `git diff`
   shows only the flag edits (11 files, 140 insertions, 142 deletions; `ch01_01_practice.tex` and `ch01_03_practice.tex` untouched).

## Checks after applying

- Braces: every edited file balanced, as at HEAD; `\begin`/`\end` sequences identical to HEAD; `\val`/`\SI`/`\si`/
  `\ref`/`\eqref`/`\term`/`\label` multisets identical to HEAD; `$` counts even (changes only from F46, F63, F90).
- `python -I tools\numbers_de.py ch01` (from `translations/de`): 13 files, 0 with problems.
- Not built (the chapter lead runs the print/HTML build and gate). Not committed.
