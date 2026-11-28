# Fluency fixes, Chapter 7 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences in step 2 of
  `translations/de/agents/fluency_run_brief.md`, prompt version 1)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch07/fluency_flags.md` (168 F-flags: 49 should-fix, 119 suggestions; none for OS)
- Method: a Python script parsed every flag (Where, Severity, Pattern, Now, Proposed) and confirmed that each Now
  occurs exactly once in its file (all 16 Chapter 7 files use LF line endings), that no flag's Now lies inside another
  flag's Now or Proposed and that no two Now regions overlap, then replaced Now with Proposed and reported applied /
  not found. Before applying, each flag was read in its file context, and against `book/src/ch07*.tex` where the
  rewrite moves or adds words. A second script compared every edited file with its copy from before the run: the
  multisets of `\val`, `\SI` (both arguments), `\ref`, `\eqref`, `\label`, `\term`, `\index`, the digits, the
  `$` count and the inline math segments are unchanged in all 15 edited files; brace counts are balanced and
  unchanged. Today's uncommitted edit by another agent in `ch07_02.tex` (lines 398–403, the kelvin values dropped
  after the two Celsius temperatures) is kept; no flag touched it.

## Result

All 168 flags applied as written; none not applied.

- (a) Now text no longer in the file: none; every Now was found exactly once in the current working copy.
- (b) Proposed text leaves a relative pronoun that can point to two nouns or be read as subject or object: none.
  Checked every relative pronoun in the Proposed texts; the new ones ("welche" in F103 and F107, "aus dem" in F67,
  "deren" in F77, "das" in F121) each have one antecedent by gender, number or verb agreement, and several flags
  (F10, F43, F53, F66, F83, F93, F131, F136, F147) remove such pronouns.
- (c) Changes a `\val`, `\SI`, label, `\ref`, `\term` or a number: none (per flag and per file, by script).
- (d) Changes what the sentence says: none. Six flags read closely (notes in the table): F3, F10, F77, F99, F141, F156.

## Flags

| Flag | Where | Severity | Pattern | Status |
| --- | --- | --- | --- | --- |
| F1 | ch07_01.tex:12–14 | should-fix | B | applied |
| F2 | ch07_01.tex:14–15 | should-fix | B | applied |
| F3 | ch07_01.tex:23–24 | suggestion | C | applied; "fügte ... hinzu" reads as Konjunktiv II against the present-tense context |
| F4 | ch07_01.tex:36–39 | suggestion | B | applied |
| F5 | ch07_01.tex:44–45 | suggestion | B | applied |
| F6 | ch07_01.tex:47–49 | suggestion | D | applied |
| F7 | ch07_01.tex:65–67 | suggestion | G | applied |
| F8 | ch07_01.tex:86–87 | suggestion | B | applied |
| F9 | ch07_01.tex:90–91 | suggestion | E | applied |
| F10 | ch07_01.tex:104–105 | should-fix | C | applied; "es" can only point to "Volumen" (neuter) |
| F11 | ch07_01.tex:121–122 | suggestion | D | applied |
| F12 | ch07_01.tex:139–141 | suggestion | E | applied |
| F13 | ch07_01.tex:148 | suggestion | B | applied |
| F14 | ch07_01.tex:154 | should-fix | B | applied |
| F15 | ch07_01.tex:162–163 | should-fix | B | applied |
| F16 | ch07_01.tex:166–168 | should-fix | B | applied |
| F17 | ch07_01.tex:171–173 | should-fix | A | applied |
| F18 | ch07_01.tex:203–204 | suggestion | B | applied |
| F19 | ch07_01.tex:228–230 | suggestion | B | applied |
| F20 | ch07_01.tex:251–252 | should-fix | B | applied |
| F21 | ch07_01.tex:265 | suggestion | B | applied |
| F22 | ch07_01.tex:288 | suggestion | B | applied |
| F23 | ch07_01.tex:325–328 | should-fix | C | applied |
| F24 | ch07_01.tex:358–359 | suggestion | B | applied |
| F25 | ch07_01.tex:364–367 | should-fix | E | applied |
| F26 | ch07_01.tex:370–373 | should-fix | E | applied |
| F27 | ch07_01.tex:376–378 | suggestion | C | applied |
| F28 | ch07_01_practice.tex:9–10 | suggestion | E | applied |
| F29 | ch07_01_practice.tex:30–31 | suggestion | E | applied |
| F30 | ch07_01_practice.tex:59–61 | suggestion | B | applied |
| F31 | ch07_01_solutions.tex:23–24 | suggestion | B | applied |
| F32 | ch07_01_solutions.tex:36–38 | suggestion | B | applied |
| F33 | ch07_01_solutions.tex:41–42 | suggestion | E | applied |
| F34 | ch07_01_solutions.tex:65–66 | suggestion | B | applied |
| F35 | ch07_01_solutions.tex:100–102 | suggestion | D | applied |
| F36 | ch07_02.tex:39–42 | suggestion | B | applied |
| F37 | ch07_02.tex:81–82 | suggestion | B | applied |
| F38 | ch07_02.tex:103 | suggestion | B | applied |
| F39 | ch07_02.tex:111–113 | should-fix | E | applied |
| F40 | ch07_02.tex:141–144 | should-fix | D | applied |
| F41 | ch07_02.tex:150–152 | suggestion | B | applied |
| F42 | ch07_02.tex:155–156 | suggestion | B | applied |
| F43 | ch07_02.tex:163–165 | should-fix | E | applied |
| F44 | ch07_02.tex:168–169 | suggestion | B | applied |
| F45 | ch07_02.tex:178 | suggestion | B | applied |
| F46 | ch07_02.tex:269–272 | suggestion | A | applied |
| F47 | ch07_02.tex:277–279 | suggestion | B | applied |
| F48 | ch07_02.tex:291–293 | suggestion | D | applied |
| F49 | ch07_02.tex:295–297 | suggestion | A | applied |
| F50 | ch07_02.tex:306–309 | should-fix | A | applied |
| F51 | ch07_02.tex:314–315 | suggestion | D | applied |
| F52 | ch07_02.tex:316–318 | suggestion | B | applied |
| F53 | ch07_02.tex:340–341 | suggestion | C | applied |
| F54 | ch07_02.tex:346–347 | suggestion | B | applied |
| F55 | ch07_02.tex:386–389 | should-fix | B | applied |
| F56 | ch07_02.tex:393–394 | suggestion | B | applied |
| F57 | ch07_02.tex:410–412 | should-fix | B | applied |
| F58 | ch07_02.tex:413–415 | should-fix | G | applied |
| F59 | ch07_02.tex:419–420 | should-fix | B | applied |
| F60 | ch07_02.tex:436–437 | suggestion | B | applied |
| F61 | ch07_02.tex:456–459 | should-fix | B | applied |
| F62 | ch07_02.tex:463–465 | suggestion | B | applied |
| F63 | ch07_02.tex:481–483 | should-fix | E | applied |
| F64 | ch07_02.tex:488–491 | should-fix | B | applied |
| F65 | ch07_02.tex:494–495 | suggestion | B | applied |
| F66 | ch07_02.tex:505–507 | should-fix | B | applied |
| F67 | ch07_02_practice.tex:32–33 | should-fix | C | applied |
| F68 | ch07_02_practice.tex:48–53 | should-fix | A | applied |
| F69 | ch07_02_practice.tex:60–61 | suggestion | A | applied |
| F70 | ch07_02_practice.tex:64 | suggestion | B | applied |
| F71 | ch07_02_practice.tex:75–79 | should-fix | E | applied |
| F72 | ch07_02_practice.tex:82–83 | suggestion | B | applied |
| F73 | ch07_02_solutions.tex:17–18 | suggestion | B | applied |
| F74 | ch07_02_solutions.tex:37–39 | suggestion | B | applied |
| F75 | ch07_02_solutions.tex:73–75 | suggestion | B | applied |
| F76 | ch07_03.tex:31–32 | suggestion | B | applied |
| F77 | ch07_03.tex:40–42 | should-fix | C | applied; "deren Steigung" points to "Linie" (a phase has no slope) |
| F78 | ch07_03.tex:52–56 | should-fix | B | applied |
| F79 | ch07_03.tex:59–60 | suggestion | B | applied |
| F80 | ch07_03.tex:68–69 | should-fix | E | applied |
| F81 | ch07_03.tex:83–84 | suggestion | B | applied |
| F82 | ch07_03.tex:94–95 | suggestion | D | applied |
| F83 | ch07_03.tex:158–160 | suggestion | C | applied |
| F84 | ch07_03.tex:186 | suggestion | B | applied |
| F85 | ch07_03.tex:216 | suggestion | B | applied |
| F86 | ch07_03.tex:221–223 | suggestion | E | applied |
| F87 | ch07_03.tex:224–225 | suggestion | B | applied |
| F88 | ch07_03.tex:253–254 | suggestion | G | applied |
| F89 | ch07_03.tex:256–258 | should-fix | B | applied |
| F90 | ch07_03.tex:268–269 | suggestion | B | applied |
| F91 | ch07_03.tex:275–277 | suggestion | E | applied |
| F92 | ch07_03.tex:282–285 | should-fix | C | applied |
| F93 | ch07_03.tex:297–299 | suggestion | C | applied |
| F94 | ch07_03.tex:309–311 | suggestion | B | applied |
| F95 | ch07_03.tex:311–313 | suggestion | E | applied |
| F96 | ch07_03.tex:335–336 | suggestion | B | applied |
| F97 | ch07_03.tex:340–342 | suggestion | B | applied |
| F98 | ch07_03.tex:366–367 | suggestion | A | applied |
| F99 | ch07_03.tex:377–380 | should-fix | B | applied; "das ist" defines Osmolalität, true under either reading |
| F100 | ch07_03.tex:381–382 | suggestion | B | applied |
| F101 | ch07_03.tex:389–390 | suggestion | B | applied |
| F102 | ch07_03.tex:400–401 | suggestion | C | applied |
| F103 | ch07_03.tex:402–403 | suggestion | C | applied |
| F104 | ch07_03.tex:404–406 | suggestion | B | applied |
| F105 | ch07_03.tex:431–434 | should-fix | B | applied |
| F106 | ch07_03.tex:441–442 | suggestion | A | applied |
| F107 | ch07_03.tex:475–477 | should-fix | D | applied |
| F108 | ch07_03.tex:478–479 | should-fix | C | applied |
| F109 | ch07_03_practice.tex:9–12 | suggestion | E | applied |
| F110 | ch07_03_practice.tex:14–16 | suggestion | B | applied |
| F111 | ch07_03_practice.tex:39–40 | suggestion | B | applied |
| F112 | ch07_03_practice.tex:41–42 | suggestion | B | applied |
| F113 | ch07_03_practice.tex:71–72 | should-fix | B | applied |
| F114 | ch07_03_practice.tex:74–77 | suggestion | B | applied |
| F115 | ch07_03_solutions.tex:76–77 | suggestion | B | applied |
| F116 | ch07_03_solutions.tex:84–85 | suggestion | B | applied |
| F117 | ch07_03_solutions.tex:127–129 | should-fix | B | applied |
| F118 | ch07_04.tex:20–21 | suggestion | B | applied |
| F119 | ch07_04.tex:101–103 | suggestion | B | applied |
| F120 | ch07_04.tex:134–136 | suggestion | B | applied |
| F121 | ch07_04.tex:138–139 | suggestion | B | applied |
| F122 | ch07_04.tex:151–153 | suggestion | B | applied |
| F123 | ch07_04.tex:191–193 | suggestion | A | applied |
| F124 | ch07_04.tex:193–196 | should-fix | C | applied |
| F125 | ch07_04.tex:198 | suggestion | A | applied |
| F126 | ch07_04.tex:201–203 | suggestion | E | applied |
| F127 | ch07_04.tex:204–205 | suggestion | A | applied |
| F128 | ch07_04.tex:224–226 | suggestion | B | applied |
| F129 | ch07_04.tex:279–282 | should-fix | A | applied |
| F130 | ch07_04.tex:289 | suggestion | B | applied |
| F131 | ch07_04.tex:302–304 | suggestion | C | applied |
| F132 | ch07_04.tex:337–339 | suggestion | A | applied |
| F133 | ch07_04.tex:340–342 | suggestion | C | applied |
| F134 | ch07_04.tex:359–361 | suggestion | C | applied |
| F135 | ch07_04.tex:410 | suggestion | A | applied |
| F136 | ch07_04.tex:437 | suggestion | C | applied |
| F137 | ch07_04_practice.tex:6 | suggestion | B | applied |
| F138 | ch07_04_practice.tex:52–53 | suggestion | E | applied |
| F139 | ch07_04_practice.tex:65–66 | suggestion | B | applied |
| F140 | ch07_04_solutions.tex:65–66 | should-fix | B | applied |
| F141 | ch07_04_solutions.tex:87–88 | should-fix | D | applied; x_A is the liquid mole fraction in this chapter, so "die Flüssigkeit" adds nothing new |
| F142 | ch07_04_solutions.tex:102–103 | suggestion | D | applied |
| F143 | ch07_05.tex:12–13 | suggestion | A | applied |
| F144 | ch07_05.tex:21–22 | suggestion | B | applied |
| F145 | ch07_05.tex:28–29 | suggestion | B | applied |
| F146 | ch07_05.tex:51–52 | suggestion | B | applied |
| F147 | ch07_05.tex:62–64 | should-fix | C | applied |
| F148 | ch07_05.tex:69–71 | should-fix | B | applied |
| F149 | ch07_05.tex:107–109 | should-fix | B | applied |
| F150 | ch07_05.tex:137–139 | should-fix | B | applied |
| F151 | ch07_05.tex:164 | suggestion | B | applied |
| F152 | ch07_05.tex:192–193 | suggestion | B | applied |
| F153 | ch07_05.tex:217–220 | should-fix | B | applied |
| F154 | ch07_05.tex:237–238 | suggestion | B | applied |
| F155 | ch07_05.tex:247–249 | suggestion | E | applied |
| F156 | ch07_05.tex:255–256 | suggestion | F | applied; "ständig durchmischt" keeps "moving and mixed" (book/src/ch07_05.tex:240) |
| F157 | ch07_05.tex:260–262 | should-fix | B | applied |
| F158 | ch07_05.tex:285 | suggestion | B | applied |
| F159 | ch07_05.tex:315–316 | suggestion | E | applied |
| F160 | ch07_05.tex:364–367 | suggestion | G | applied |
| F161 | ch07_05.tex:401–403 | suggestion | A | applied |
| F162 | ch07_05_practice.tex:8–9 | suggestion | E | applied |
| F163 | ch07_05_practice.tex:12–13 | suggestion | B | applied |
| F164 | ch07_05_practice.tex:28–30 | suggestion | E | applied |
| F165 | ch07_05_practice.tex:45–46 | should-fix | B | applied |
| F166 | ch07_05_practice.tex:52 | suggestion | D | applied |
| F167 | ch07_05_solutions.tex:12–13 | suggestion | B | applied |
| F168 | ch07_05_solutions.tex:67–70 | should-fix | A | applied |

## Counts

| | Should-fix | Suggestion | Total |
| --- | --- | --- | --- |
| Flags | 49 | 119 | 168 |
| Applied | 49 | 119 | 168 |
| Not applied | 0 | 0 | 0 |

Files edited: 15 (`ch07_01` … `ch07_05`, each with practice and solutions); `ch07_opener.tex` had no flags.
No string files named by any flag; none edited.

## numbers_de

`python -I tools/numbers_de.py ch07` (from `translations/de`, after the edits): 16 files, 0 with problems.

## Build and gate

By the chapter lead, 2026-11-24 12:07–12:17 ET, job `de_flu_ch07` (`.\build_de.ps1 -Chapters 7 -Job de_flu_ch07`, then `.\gate_de.ps1`):

- Build: print and HTML without errors; 0 English fallbacks; German pass of the HTML 0 problems; overfull boxes 0.
- **GATE PASSED**: veraPDF PDF/UA-2 PASS; axe-core 52 runs, 0 violations, 0 pages wider than 320 px; reflow 13 pages, FAIL 0, OVERHANG 0, OK-SCROLL 9; numbers_de 16 files, 0 with problems.
- Pages: 35, against 35 in the last gated build of the chapter, de21b_ch07 (2026-11-24, the number-heavy set).
