# Fluency fixes, Chapter 13 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences in step 2 of
  `translations/de/agents/fluency_run_brief.md`, prompt version 1)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch13/fluency_flags.md` (200 F-flags: 60 should-fix, 140 suggestions); OS's pilot
  judgment `translations/de/checks/ch10/fluency_sample_os.md` read for the pronoun rule
- Method: every flag read in context in the German file; flags that touch meaning checked against
  `book/src/ch13_*.tex`. A Python script (written with the Write tool) parsed the flags, converted Now and Proposed to
  each file's line endings (`ch13_02.tex` and `ch13_04.tex` are CRLF, the rest LF; both kept), confirmed that each Now
  occurs exactly once, replaced it with Proposed and reported applied / not found. No flag's Now lies inside another
  flag's Now or Proposed (checked by the same script). After the replacements the script compared each edited file
  with its previous version: the multisets of `\val`, `\SI`, `\si`, `\ref`, `\eqref`, `\label`, `\term`,
  `\opchemterm`, `\index`, `\engl`, `\step` and `\textit` arguments, the digit strings, the `$` count and the brace
  counts are unchanged in all 13 files. No string file was named by a flag; none was edited.

## Result

197 of 200 flags applied as written (58 should-fix, 139 suggestions); 3 not applied. All 200 Now texts were found
exactly once (no Chapter 13 file had been changed today before this run).

- (a) Now text no longer in the file: none.
- (b) Proposed leaves an ambiguous relative pronoun: none. Four proposals keep a relative pronoun after a genitive or
  unit phrase that the translation already had; in each, both grammatical readings say the same thing or one is
  nonsense, so the reading cannot go wrong: F26 ("der Mikrowellenstrahlung, die Caesium-133-Atome … absorbieren":
  the frequency or the radiation that the atoms absorb), F49 ("ein Muster des elektrischen Felds, das zwischen die
  Wände passt"), F52 ("Energie pro Volumeneinheit, die auf Strahlung … entfällt"), F94 ("die Zahl der Photonen, die
  der Strahl … aussendet"). These are applied; the lead may prefer to show F49 to OS.
- (c) Would change a `\val`, `\SI`, label, `\ref`, `\term` or a number: none (script check above).
- (d) Changes what the sentence says: none found. Checked against the English: F5 ("das zweite Bild" for "the other
  half of the story"), F7, F21 ("aus dem Kurzbeispiel": the sodium line is in the quick box above), F42, F66
  ("Beides ist in guter Übereinstimmung": the English "in good agreement with a single temperature" closes both
  statements), F72 ("als Beispiel" for "both values chosen for illustration", as Ch. 10 F60), F110 ("ihre einzige
  Konstante": the formula has one constant, which is fitted), F121, F150, F196, F198.
- For OS (not applied): F85, F106, F132, the three items of the checker's "For OS" section, each a slight shift of
  wording ("gehört" for "needs it"; added "finden"; "zu erwarten" for "predicts").

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 60 | 140 | 200 |
| Applied | 58 | 139 | 197 |
| Not applied (for OS) | 2 (F85, F132) | 1 (F106) | 3 |

## numbers_de

`python -I tools/numbers_de.py ch13` (from `translations/de`): 13 files, 0 with problems.

## Flags

| Flag | Where | Severity | Pattern | Status |
| --- | --- | --- | --- | --- |
| F1 | ch13_opener.tex:6–7 | suggestion | F | applied |
| F2 | ch13_01.tex:6 | suggestion | B | applied |
| F3 | ch13_01.tex:13 | suggestion | A | applied |
| F4 | ch13_01.tex:14–15 | should-fix | B | applied |
| F5 | ch13_01.tex:31 | suggestion | D | applied |
| F6 | ch13_01.tex:32–33 | suggestion | A | applied |
| F7 | ch13_01.tex:44–45 | should-fix | B | applied |
| F8 | ch13_01.tex:49–50 | suggestion | B | applied |
| F9 | ch13_01.tex:97–99 | should-fix | B | applied |
| F10 | ch13_01.tex:118–119 | suggestion | B | applied |
| F11 | ch13_01.tex:125–126 | suggestion | B | applied |
| F12 | ch13_01.tex:130–131 | suggestion | B | applied |
| F13 | ch13_01.tex:132–134 | should-fix | A | applied |
| F14 | ch13_01.tex:143–144 | suggestion | D | applied |
| F15 | ch13_01.tex:160–161 | should-fix | B | applied |
| F16 | ch13_01.tex:200 | suggestion | B | applied |
| F17 | ch13_01.tex:202 | suggestion | B | applied |
| F18 | ch13_01.tex:218 | suggestion | D | applied |
| F19 | ch13_01.tex:223–225 | should-fix | B | applied |
| F20 | ch13_01.tex:230–231 | suggestion | A | applied |
| F21 | ch13_01.tex:232 | suggestion | D | applied |
| F22 | ch13_01.tex:256–258 | suggestion | G | applied |
| F23 | ch13_01.tex:262–266 | should-fix | B | applied |
| F24 | ch13_01.tex:266–268 | suggestion | C | applied |
| F25 | ch13_01.tex:273–274 | suggestion | B | applied |
| F26 | ch13_01.tex:284–285 | should-fix | B | applied; keeps the translation's "der Mikrowellenstrahlung, die" (both readings say the same) |
| F27 | ch13_01.tex:311–313 | should-fix | C | applied |
| F28 | ch13_01.tex:337–338 | suggestion | C | applied |
| F29 | ch13_01.tex:339–341 | should-fix | B | applied |
| F30 | ch13_01.tex:341–342 | suggestion | B | applied |
| F31 | ch13_01.tex:347–348 | suggestion | B | applied |
| F32 | ch13_01.tex:360–361 | should-fix | E | applied |
| F33 | ch13_01.tex:382–384 | should-fix | B | applied |
| F34 | ch13_01.tex:389–390 | suggestion | D | applied |
| F35 | ch13_01.tex:399 | suggestion | B | applied |
| F36 | ch13_01.tex:407–408 | suggestion | B | applied |
| F37 | ch13_01.tex:429–430 | suggestion | D | applied |
| F38 | ch13_01.tex:451–454 | should-fix | B | applied |
| F39 | ch13_01_practice.tex:7 | suggestion | C | applied |
| F40 | ch13_01_solutions.tex:52 | suggestion | B | applied |
| F41 | ch13_01_solutions.tex:90 | suggestion | D | applied |
| F42 | ch13_01_solutions.tex:109–110 | suggestion | B | applied |
| F43 | ch13_02.tex:12–13 | suggestion | A | applied |
| F44 | ch13_02.tex:15–16 | should-fix | B | applied |
| F45 | ch13_02.tex:23–24 | should-fix | C | applied |
| F46 | ch13_02.tex:38 | suggestion | D | applied |
| F47 | ch13_02.tex:45–46 | suggestion | E | applied |
| F48 | ch13_02.tex:49–50 | should-fix | C | applied |
| F49 | ch13_02.tex:53–54 | should-fix | B | applied; keeps the translation's "des elektrischen Felds, das" (both readings say the same) |
| F50 | ch13_02.tex:60 | should-fix | B | applied |
| F51 | ch13_02.tex:64–65 | should-fix | B | applied |
| F52 | ch13_02.tex:79–81 | should-fix | C | applied; "pro Volumeneinheit, die" cannot sensibly take the pronoun |
| F53 | ch13_02.tex:81–83 | should-fix | G | applied |
| F54 | ch13_02.tex:86–87 | suggestion | F | applied |
| F55 | ch13_02.tex:98 | suggestion | B | applied |
| F56 | ch13_02.tex:104–105 | suggestion | B | applied |
| F57 | ch13_02.tex:121–122 | should-fix | B | applied |
| F58 | ch13_02.tex:152–153 | suggestion | A | applied |
| F59 | ch13_02.tex:170–171 | suggestion | B | applied |
| F60 | ch13_02.tex:205–206 | suggestion | B | applied |
| F61 | ch13_02.tex:211–212 | suggestion | G | applied |
| F62 | ch13_02.tex:223–224 | suggestion | D | applied |
| F63 | ch13_02.tex:257–258 | suggestion | D | applied |
| F64 | ch13_02.tex:260 | suggestion | B | applied |
| F65 | ch13_02.tex:310–311 | suggestion | E | applied |
| F66 | ch13_02.tex:328–331 | should-fix | A | applied; "Beides" checked against the English ("in good agreement" closes both statements) |
| F67 | ch13_02.tex:349–352 | suggestion | B | applied |
| F68 | ch13_02.tex:368–369 | suggestion | A | applied |
| F69 | ch13_02.tex:375–376 | should-fix | B | applied |
| F70 | ch13_02.tex:378–379 | suggestion | C | applied |
| F71 | ch13_02.tex:379–382 | should-fix | B | applied |
| F72 | ch13_02.tex:394–397 | suggestion | B | applied |
| F73 | ch13_02.tex:402–403 | suggestion | B | applied |
| F74 | ch13_02.tex:414–415 | should-fix | B | applied |
| F75 | ch13_02.tex:424–425 | should-fix | B | applied |
| F76 | ch13_02.tex:427–428 | suggestion | B | applied |
| F77 | ch13_02.tex:450–451 | suggestion | B | applied |
| F78 | ch13_02.tex:451–453 | suggestion | B | applied |
| F79 | ch13_02.tex:454–455 | suggestion | B | applied |
| F80 | ch13_02.tex:466–468 | should-fix | C | applied |
| F81 | ch13_02.tex:482–484 | suggestion | B | applied |
| F82 | ch13_02.tex:486–487 | suggestion | A | applied |
| F83 | ch13_02.tex:501–502 | suggestion | B | applied |
| F84 | ch13_02.tex:504–506 | should-fix | B | applied |
| F85 | ch13_02.tex:521 | should-fix | C | not applied: for OS (checker's "For OS" item 1, "gehört" for "needs it") |
| F86 | ch13_02_practice.tex:10–11 | suggestion | B | applied |
| F87 | ch13_02_practice.tex:19–21 | suggestion | B | applied |
| F88 | ch13_02_practice.tex:35–36 | suggestion | B | applied |
| F89 | ch13_02_practice.tex:45 | suggestion | D | applied |
| F90 | ch13_02_practice.tex:52–53 | suggestion | B | applied |
| F91 | ch13_02_practice.tex:59–60 | suggestion | B | applied |
| F92 | ch13_02_solutions.tex:35–36 | suggestion | B | applied |
| F93 | ch13_02_solutions.tex:54–55 | suggestion | B | applied |
| F94 | ch13_02_solutions.tex:58–60 | should-fix | E | applied; "der Photonen, die der Strahl" (a beam emits photons, not a number) |
| F95 | ch13_02_solutions.tex:84–86 | suggestion | B | applied |
| F96 | ch13_02_solutions.tex:112–114 | suggestion | C | applied |
| F97 | ch13_02_solutions.tex:134–135 | suggestion | B | applied |
| F98 | ch13_02_solutions.tex:136–137 | suggestion | B | applied |
| F99 | ch13_03.tex:5–6 | should-fix | B | applied |
| F100 | ch13_03.tex:8–9 | suggestion | C | applied |
| F101 | ch13_03.tex:10–11 | suggestion | B | applied |
| F102 | ch13_03.tex:12–13 | suggestion | A | applied |
| F103 | ch13_03.tex:22–24 | suggestion | C | applied |
| F104 | ch13_03.tex:26–28 | should-fix | A | applied |
| F105 | ch13_03.tex:48–49 | suggestion | E | applied |
| F106 | ch13_03.tex:60–61 | suggestion | D | not applied: for OS (checker's "For OS" item 3, adds "finden") |
| F107 | ch13_03.tex:91–93 | suggestion | F | applied |
| F108 | ch13_03.tex:98–100 | should-fix | C | applied |
| F109 | ch13_03.tex:112 | should-fix | C | applied |
| F110 | ch13_03.tex:113–114 | suggestion | F | applied |
| F111 | ch13_03.tex:157–158 | suggestion | E | applied |
| F112 | ch13_03.tex:170–171 | suggestion | B | applied |
| F113 | ch13_03.tex:172 | suggestion | A | applied |
| F114 | ch13_03.tex:178–180 | should-fix | B | applied |
| F115 | ch13_03.tex:193 | suggestion | B | applied |
| F116 | ch13_03.tex:204–205 | suggestion | F | applied |
| F117 | ch13_03.tex:240–242 | should-fix | B | applied |
| F118 | ch13_03.tex:248 | suggestion | C | applied |
| F119 | ch13_03.tex:250–252 | should-fix | A | applied |
| F120 | ch13_03.tex:266 | suggestion | D | applied |
| F121 | ch13_03.tex:271–273 | should-fix | B | applied |
| F122 | ch13_03.tex:277 | suggestion | B | applied |
| F123 | ch13_03.tex:280–283 | should-fix | B | applied |
| F124 | ch13_03.tex:290–291 | suggestion | C | applied |
| F125 | ch13_03.tex:296–298 | suggestion | B | applied |
| F126 | ch13_03.tex:306–307 | suggestion | E | applied |
| F127 | ch13_03.tex:337–339 | should-fix | B | applied |
| F128 | ch13_03.tex:365–367 | suggestion | B | applied |
| F129 | ch13_03.tex:384–385 | suggestion | G | applied |
| F130 | ch13_03.tex:408–410 | suggestion | B | applied |
| F131 | ch13_03.tex:412–413 | suggestion | G | applied |
| F132 | ch13_03.tex:439–441 | should-fix | C | not applied: for OS (checker's "For OS" item 2, "zu erwarten" for "predicts") |
| F133 | ch13_03.tex:442 | suggestion | B | applied |
| F134 | ch13_03.tex:453–456 | should-fix | E | applied |
| F135 | ch13_03.tex:493–494 | should-fix | E | applied |
| F136 | ch13_03.tex:497–498 | should-fix | C | applied |
| F137 | ch13_03.tex:524–525 | suggestion | E | applied |
| F138 | ch13_03_practice.tex:5 | suggestion | D | applied |
| F139 | ch13_03_practice.tex:13–15 | suggestion | B | applied |
| F140 | ch13_03_practice.tex:24–25 | suggestion | B | applied |
| F141 | ch13_03_practice.tex:32–34 | suggestion | B | applied |
| F142 | ch13_03_practice.tex:51–52 | suggestion | B | applied |
| F143 | ch13_03_practice.tex:64–65 | suggestion | B | applied |
| F144 | ch13_03_practice.tex:74–76 | should-fix | C | applied |
| F145 | ch13_03_solutions.tex:7–8 | suggestion | B | applied |
| F146 | ch13_03_solutions.tex:25–27 | suggestion | E | applied |
| F147 | ch13_03_solutions.tex:32–33 | suggestion | B | applied |
| F148 | ch13_03_solutions.tex:60–61 | suggestion | C | applied |
| F149 | ch13_03_solutions.tex:119–121 | suggestion | B | applied |
| F150 | ch13_04.tex:11–14 | should-fix | B | applied |
| F151 | ch13_04.tex:18–19 | suggestion | A | applied |
| F152 | ch13_04.tex:20–22 | should-fix | A | applied |
| F153 | ch13_04.tex:43–44 | suggestion | A | applied |
| F154 | ch13_04.tex:49 | suggestion | C | applied |
| F155 | ch13_04.tex:51–53 | suggestion | B | applied |
| F156 | ch13_04.tex:63–64 | suggestion | C | applied |
| F157 | ch13_04.tex:66–67 | suggestion | B | applied |
| F158 | ch13_04.tex:71–72 | suggestion | F | applied |
| F159 | ch13_04.tex:110–111 | should-fix | B | applied |
| F160 | ch13_04.tex:118–120 | should-fix | B | applied |
| F161 | ch13_04.tex:139–140 | suggestion | B | applied |
| F162 | ch13_04.tex:161–164 | should-fix | C | applied |
| F163 | ch13_04.tex:174–175 | suggestion | B | applied |
| F164 | ch13_04.tex:188–193 | should-fix | B | applied |
| F165 | ch13_04.tex:203–204 | suggestion | D | applied |
| F166 | ch13_04.tex:224–225 | suggestion | G | applied |
| F167 | ch13_04.tex:249–250 | suggestion | B | applied |
| F168 | ch13_04.tex:254–255 | suggestion | D | applied |
| F169 | ch13_04.tex:261–262 | suggestion | E | applied |
| F170 | ch13_04.tex:270–272 | suggestion | B | applied |
| F171 | ch13_04.tex:286–287 | suggestion | C | applied |
| F172 | ch13_04.tex:288–289 | suggestion | B | applied |
| F173 | ch13_04.tex:293–295 | should-fix | B | applied |
| F174 | ch13_04.tex:316–317 | suggestion | B | applied |
| F175 | ch13_04.tex:328–330 | should-fix | C | applied |
| F176 | ch13_04.tex:330–331 | suggestion | B | applied |
| F177 | ch13_04.tex:342–343 | suggestion | B | applied |
| F178 | ch13_04.tex:362–364 | suggestion | C | applied |
| F179 | ch13_04.tex:375 | suggestion | D | applied |
| F180 | ch13_04.tex:376–378 | suggestion | E | applied |
| F181 | ch13_04.tex:384 | suggestion | G | applied |
| F182 | ch13_04.tex:414–416 | should-fix | A | applied |
| F183 | ch13_04.tex:424–425 | suggestion | A | applied |
| F184 | ch13_04.tex:430–432 | suggestion | E | applied |
| F185 | ch13_04.tex:437–439 | should-fix | B | applied |
| F186 | ch13_04.tex:450–454 | should-fix | B | applied |
| F187 | ch13_04.tex:454–455 | suggestion | F | applied |
| F188 | ch13_04.tex:462–463 | suggestion | B | applied |
| F189 | ch13_04_practice.tex:9–10 | should-fix | B | applied |
| F190 | ch13_04_practice.tex:21–22 | suggestion | B | applied |
| F191 | ch13_04_practice.tex:27–30 | should-fix | C | applied |
| F192 | ch13_04_practice.tex:34–35 | suggestion | B | applied |
| F193 | ch13_04_practice.tex:41–42 | suggestion | B | applied |
| F194 | ch13_04_practice.tex:54–55 | suggestion | B | applied |
| F195 | ch13_04_solutions.tex:5–6 | suggestion | A | applied |
| F196 | ch13_04_solutions.tex:69–70 | suggestion | E | applied |
| F197 | ch13_04_solutions.tex:82–83 | suggestion | B | applied |
| F198 | ch13_04_solutions.tex:97 | suggestion | E | applied |
| F199 | ch13_04_solutions.tex:125–126 | suggestion | B | applied |
| F200 | ch13_04_solutions.tex:132–134 | should-fix | B | applied |

## Build and gate

By the chapter lead, 2026-11-24 12:57–13:04 ET, job `de_flu_ch13` (`.\build_de.ps1 -Chapters 13 -Job de_flu_ch13`, then `.\gate_de.ps1`):

- Build: print and HTML without errors; 0 English fallbacks; German pass of the HTML 0 problems; overfull boxes 0.
- **GATE PASSED**: veraPDF PDF/UA-2 PASS; axe-core 48 runs, 0 violations, 0 pages wider than 320 px; reflow 12 pages, FAIL 0, OVERHANG 0, OK-SCROLL 7; numbers_de 13 files, 0 with problems.
- Pages: 30, against 30 in the last gated build of the chapter, de21_ch13 (2026-11-24).
