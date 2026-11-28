# Fluency fixes, Chapter 11 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences in step 2 of
  `translations/de/agents/fluency_run_brief.md`, prompt version 1)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch11/fluency_flags.md` (181 F-flags: 57 should-fix, 124 suggestions; none "for OS")
- Rules read: CLAUDE.md, the role file, the run brief, `translations/de/checks/ch10/fluency_sample_os.md`
- Method: a Python script parsed the flags, confirmed that every **Now** occurs exactly once in its file (newlines
  matched as `\r?\n`, so the CRLF files and the mixed endings of `ch11_02.tex` are kept; each replacement takes the
  line ending of the text it replaces), checked that no two **Now** spans overlap and that no **Now** recurs inside
  another flag's **Proposed**, and replaced each **Now** with its **Proposed** in flag order. Before applying, each
  flag was read in its paragraph; the flags whose meaning or pronouns needed it were compared with the English in
  `book/src/ch11*.tex` (F14, F29, F69, F121, F125, F143, F165, F166, F178 among them), and every proposal was scanned
  by script for relative and personal pronouns that the **Now** did not contain. A second script compared each edited
  file with its state before the run: multisets of `\val`, `\SI`, `\ref`, `\eqref`, `\label`, `\term` and `\engl`
  arguments, digits outside `\val`/`\ref`/`\label` keys, `$` and brace counts, line endings.
- The uncommitted edit of today in `ch11_03.tex` (first Euler step with the `-txt` `\val` keys) is kept: no flag
  touches those lines, and the `\val` multiset of the file is unchanged.

## Result

180 of 181 flags applied as written; 1 not applied.

Exceptions:

- (a) Now no longer in the file: none. All 181 **Now** texts were found exactly once; no overlaps.
- (b) Ambiguous relative pronoun: **F14** (suggestion, 11.1, JPL activation energy). The proposal introduces
  "der Aktivierungsenergie, die das \engl{Jet Propulsion Laboratory} (JPL) der NASA in seiner Bewertung …
  empfiehlt": until "seiner", "die" can be read as subject and "das JPL" as object, the pattern OS rejected in the
  Chapter 10 pilot (F98). The current sentence stays. (A form without the ambiguity, such as "die vom JPL … empfohlen
  wird", would be a new proposal, not this flag.)
- (c) Change to `\val`, `\SI`, label, `\ref`, `\term` or a number: none. The macro check finds every argument
  multiset unchanged in all nine edited files. The differences it reports are all intended by their flags and are not
  numbers: `ch11_02.tex` +1 `$K_\mathrm{M}$` (F92 names the subject "Dabei ist $K_\mathrm{M}$ größer …");
  `ch11_03.tex` +2 `$\mathrm{HBrO_2}$` (F154 and F162 name the species instead of a pronoun; the digit 2 is the
  formula's subscript), hence `$` +4, braces +2, digits +2 (two "2").
- (d) Change of meaning against the English: none found. Checked in particular: F178 (the English states the loop
  direction as a conditional; the proposal states it for the loop of the problem, with the same conclusion), F69
  ("Liegt er in einer anderen Phase vor" for "One in a different phase"), F121 (the equation is the Langmuir isotherm,
  as the caption of Figure 11.x already says), F125 ("its two end points" = first and last point), F143 ("it" = the
  rate equations), F165 (the reduced relative "pumped … through a flow reactor" as a "wenn" clause).

Pronouns introduced by the proposals were each read for a second referent; none has one (F9, F10, F11 "er", F33
"sie", F39, F57, F69 "er", F90 "sie", F98 "der", F108 "die … hergeleitet wird", F131, F134 "er", F139, F147 "ihre",
F154, F162, F165 "es", F178 "sie"). Pronouns that the **Now** already had and that a proposal leaves untouched are not
counted as (b).

## Flags

| Flag | File | Severity | Status |
| --- | --- | --- | --- |
| F1 | ch11_01.tex | suggestion | applied |
| F2 | ch11_01.tex | should-fix | applied |
| F3 | ch11_01.tex | suggestion | applied |
| F4 | ch11_01.tex | suggestion | applied |
| F5 | ch11_01.tex | suggestion | applied |
| F6 | ch11_01.tex | suggestion | applied |
| F7 | ch11_01.tex | suggestion | applied |
| F8 | ch11_01.tex | should-fix | applied |
| F9 | ch11_01.tex | should-fix | applied |
| F10 | ch11_01.tex | should-fix | applied |
| F11 | ch11_01.tex | suggestion | applied |
| F12 | ch11_01.tex | suggestion | applied |
| F13 | ch11_01.tex | should-fix | applied |
| F14 | ch11_01.tex | suggestion | not applied: (b), "die das JPL … empfiehlt" reads as subject or object until "seiner" |
| F15 | ch11_01.tex | suggestion | applied |
| F16 | ch11_01.tex | suggestion | applied |
| F17 | ch11_01.tex | should-fix | applied |
| F18 | ch11_01.tex | suggestion | applied |
| F19 | ch11_01.tex | suggestion | applied |
| F20 | ch11_01.tex | suggestion | applied |
| F21 | ch11_01.tex | suggestion | applied |
| F22 | ch11_01.tex | should-fix | applied |
| F23 | ch11_01.tex | suggestion | applied |
| F24 | ch11_01.tex | suggestion | applied |
| F25 | ch11_01.tex | suggestion | applied |
| F26 | ch11_01.tex | suggestion | applied |
| F27 | ch11_01.tex | suggestion | applied |
| F28 | ch11_01.tex | suggestion | applied |
| F29 | ch11_01.tex | suggestion | applied |
| F30 | ch11_01.tex | suggestion | applied |
| F31 | ch11_01.tex | suggestion | applied |
| F32 | ch11_01.tex | should-fix | applied |
| F33 | ch11_01.tex | should-fix | applied |
| F34 | ch11_01.tex | should-fix | applied |
| F35 | ch11_01.tex | suggestion | applied |
| F36 | ch11_01.tex | suggestion | applied |
| F37 | ch11_01.tex | should-fix | applied |
| F38 | ch11_01.tex | suggestion | applied |
| F39 | ch11_01.tex | should-fix | applied |
| F40 | ch11_01.tex | should-fix | applied |
| F41 | ch11_01.tex | should-fix | applied |
| F42 | ch11_01.tex | should-fix | applied |
| F43 | ch11_01.tex | suggestion | applied |
| F44 | ch11_01_practice.tex | suggestion | applied |
| F45 | ch11_01_practice.tex | suggestion | applied |
| F46 | ch11_01_practice.tex | should-fix | applied |
| F47 | ch11_01_practice.tex | should-fix | applied |
| F48 | ch11_01_practice.tex | suggestion | applied |
| F49 | ch11_01_practice.tex | suggestion | applied |
| F50 | ch11_01_practice.tex | should-fix | applied |
| F51 | ch11_01_practice.tex | should-fix | applied |
| F52 | ch11_01_practice.tex | suggestion | applied |
| F53 | ch11_01_practice.tex | suggestion | applied |
| F54 | ch11_01_practice.tex | should-fix | applied |
| F55 | ch11_01_practice.tex | suggestion | applied |
| F56 | ch11_01_practice.tex | should-fix | applied |
| F57 | ch11_01_practice.tex | should-fix | applied |
| F58 | ch11_01_practice.tex | suggestion | applied |
| F59 | ch11_01_solutions.tex | suggestion | applied |
| F60 | ch11_01_solutions.tex | suggestion | applied |
| F61 | ch11_01_solutions.tex | suggestion | applied |
| F62 | ch11_01_solutions.tex | should-fix | applied |
| F63 | ch11_01_solutions.tex | suggestion | applied |
| F64 | ch11_01_solutions.tex | suggestion | applied |
| F65 | ch11_01_solutions.tex | suggestion | applied |
| F66 | ch11_01_solutions.tex | suggestion | applied |
| F67 | ch11_01_solutions.tex | suggestion | applied |
| F68 | ch11_02.tex | should-fix | applied |
| F69 | ch11_02.tex | should-fix | applied |
| F70 | ch11_02.tex | should-fix | applied |
| F71 | ch11_02.tex | suggestion | applied |
| F72 | ch11_02.tex | suggestion | applied |
| F73 | ch11_02.tex | suggestion | applied |
| F74 | ch11_02.tex | should-fix | applied |
| F75 | ch11_02.tex | should-fix | applied |
| F76 | ch11_02.tex | suggestion | applied |
| F77 | ch11_02.tex | suggestion | applied |
| F78 | ch11_02.tex | suggestion | applied |
| F79 | ch11_02.tex | suggestion | applied |
| F80 | ch11_02.tex | should-fix | applied |
| F81 | ch11_02.tex | suggestion | applied |
| F82 | ch11_02.tex | suggestion | applied |
| F83 | ch11_02.tex | suggestion | applied |
| F84 | ch11_02.tex | suggestion | applied |
| F85 | ch11_02.tex | should-fix | applied |
| F86 | ch11_02.tex | suggestion | applied |
| F87 | ch11_02.tex | suggestion | applied |
| F88 | ch11_02.tex | suggestion | applied |
| F89 | ch11_02.tex | should-fix | applied |
| F90 | ch11_02.tex | should-fix | applied |
| F91 | ch11_02.tex | should-fix | applied |
| F92 | ch11_02.tex | suggestion | applied |
| F93 | ch11_02.tex | suggestion | applied |
| F94 | ch11_02.tex | suggestion | applied |
| F95 | ch11_02.tex | suggestion | applied |
| F96 | ch11_02.tex | suggestion | applied |
| F97 | ch11_02.tex | should-fix | applied |
| F98 | ch11_02.tex | should-fix | applied |
| F99 | ch11_02.tex | should-fix | applied |
| F100 | ch11_02.tex | suggestion | applied |
| F101 | ch11_02.tex | suggestion | applied |
| F102 | ch11_02.tex | suggestion | applied |
| F103 | ch11_02.tex | should-fix | applied |
| F104 | ch11_02.tex | should-fix | applied |
| F105 | ch11_02.tex | should-fix | applied |
| F106 | ch11_02.tex | should-fix | applied |
| F107 | ch11_02.tex | should-fix | applied |
| F108 | ch11_02.tex | should-fix | applied |
| F109 | ch11_02.tex | suggestion | applied |
| F110 | ch11_02.tex | suggestion | applied |
| F111 | ch11_02.tex | should-fix | applied |
| F112 | ch11_02.tex | suggestion | applied |
| F113 | ch11_02.tex | suggestion | applied |
| F114 | ch11_02_practice.tex | suggestion | applied |
| F115 | ch11_02_practice.tex | suggestion | applied |
| F116 | ch11_02_practice.tex | suggestion | applied |
| F117 | ch11_02_practice.tex | suggestion | applied |
| F118 | ch11_02_practice.tex | suggestion | applied |
| F119 | ch11_02_practice.tex | should-fix | applied |
| F120 | ch11_02_practice.tex | suggestion | applied |
| F121 | ch11_02_practice.tex | should-fix | applied |
| F122 | ch11_02_practice.tex | suggestion | applied |
| F123 | ch11_02_solutions.tex | suggestion | applied |
| F124 | ch11_02_solutions.tex | suggestion | applied |
| F125 | ch11_02_solutions.tex | should-fix | applied |
| F126 | ch11_02_solutions.tex | should-fix | applied |
| F127 | ch11_02_solutions.tex | suggestion | applied |
| F128 | ch11_02_solutions.tex | suggestion | applied |
| F129 | ch11_02_solutions.tex | suggestion | applied |
| F130 | ch11_03.tex | suggestion | applied |
| F131 | ch11_03.tex | suggestion | applied |
| F132 | ch11_03.tex | suggestion | applied |
| F133 | ch11_03.tex | suggestion | applied |
| F134 | ch11_03.tex | suggestion | applied |
| F135 | ch11_03.tex | suggestion | applied |
| F136 | ch11_03.tex | suggestion | applied |
| F137 | ch11_03.tex | suggestion | applied |
| F138 | ch11_03.tex | suggestion | applied |
| F139 | ch11_03.tex | suggestion | applied |
| F140 | ch11_03.tex | suggestion | applied |
| F141 | ch11_03.tex | should-fix | applied |
| F142 | ch11_03.tex | suggestion | applied |
| F143 | ch11_03.tex | should-fix | applied |
| F144 | ch11_03.tex | should-fix | applied |
| F145 | ch11_03.tex | suggestion | applied |
| F146 | ch11_03.tex | suggestion | applied |
| F147 | ch11_03.tex | suggestion | applied |
| F148 | ch11_03.tex | should-fix | applied |
| F149 | ch11_03.tex | suggestion | applied |
| F150 | ch11_03.tex | should-fix | applied |
| F151 | ch11_03.tex | suggestion | applied |
| F152 | ch11_03.tex | suggestion | applied |
| F153 | ch11_03.tex | should-fix | applied |
| F154 | ch11_03.tex | should-fix | applied |
| F155 | ch11_03.tex | suggestion | applied |
| F156 | ch11_03.tex | suggestion | applied |
| F157 | ch11_03.tex | suggestion | applied |
| F158 | ch11_03.tex | suggestion | applied |
| F159 | ch11_03.tex | suggestion | applied |
| F160 | ch11_03.tex | suggestion | applied |
| F161 | ch11_03.tex | suggestion | applied |
| F162 | ch11_03.tex | should-fix | applied |
| F163 | ch11_03.tex | suggestion | applied |
| F164 | ch11_03.tex | suggestion | applied |
| F165 | ch11_03_practice.tex | suggestion | applied |
| F166 | ch11_03_practice.tex | suggestion | applied |
| F167 | ch11_03_practice.tex | suggestion | applied |
| F168 | ch11_03_practice.tex | suggestion | applied |
| F169 | ch11_03_practice.tex | suggestion | applied |
| F170 | ch11_03_practice.tex | suggestion | applied |
| F171 | ch11_03_practice.tex | suggestion | applied |
| F172 | ch11_03_practice.tex | suggestion | applied |
| F173 | ch11_03_solutions.tex | suggestion | applied |
| F174 | ch11_03_solutions.tex | suggestion | applied |
| F175 | ch11_03_solutions.tex | suggestion | applied |
| F176 | ch11_03_solutions.tex | suggestion | applied |
| F177 | ch11_03_solutions.tex | suggestion | applied |
| F178 | ch11_03_solutions.tex | should-fix | applied |
| F179 | ch11_03_solutions.tex | should-fix | applied |
| F180 | ch11_03_solutions.tex | suggestion | applied |
| F181 | ch11_03_solutions.tex | suggestion | applied |

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 57 | 124 | 181 |
| Applied | 57 | 123 | 180 |
| Not applied | 0 | 1 (F14) | 1 |

Files edited: nine (`ch11_01.tex`, `ch11_01_practice.tex`, `ch11_01_solutions.tex`, `ch11_02.tex`,
`ch11_02_practice.tex`, `ch11_02_solutions.tex`, `ch11_03.tex`, `ch11_03_practice.tex`, `ch11_03_solutions.tex`);
`ch11_opener.tex` has no flags. No string file named by a flag; `strings/ch11_*.py` untouched. Line endings
unchanged in kind (CRLF files stay CRLF; the two LF-only lines of `ch11_02.tex` stay LF).

## numbers_de

`python -I tools/numbers_de.py ch11` (from `translations/de`): 10 files, 0 with problems (`\val` counts: 11.1
190 / 52 / 151, 11.2 180 / 54 / 95, 11.3 125 / 46 / 130, opener 4).

## Build and gate

By the chapter lead, 2026-11-24 12:45–12:52 ET, job `de_flu_ch11` (`.\build_de.ps1 -Chapters 11 -Job de_flu_ch11`, then `.\gate_de.ps1`):

- Build: print and HTML without errors; 0 English fallbacks; German pass of the HTML 0 problems; overfull boxes 0.
- **GATE PASSED**: veraPDF PDF/UA-2 PASS; axe-core 44 runs, 0 violations, 0 pages wider than 320 px; reflow 11 pages, FAIL 0, OVERHANG 1, OK-SCROLL 7; numbers_de 10 files, 0 with problems.
- Pages: 26, against 26 in the last gated build of the chapter, de21b_ch11 (2026-11-24, the number-heavy set).
