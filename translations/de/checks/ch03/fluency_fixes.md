# Fluency fixes, Chapter 3 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the changes of the fluency run brief
  (`translations/de/agents/fluency_run_brief.md`, prompt version 1, step 2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch03/fluency_flags.md` (115 F-flags: 43 should-fix, 72 suggestions; none "for OS")
- Method: a Python script parsed the flags and replaced each **Now** with its **Proposed** text by exact match
  (line endings of each file kept; `\r?\n` tolerated inside a match). Before applying, the script compared every flag's
  `\val`, `\SI`, `\ref`, `\label`, `\term`, `\engl`, `\begin`/`\end`, `$`, braces and digits in Now and Proposed: no
  difference in any flag. Each flag was then judged in context against criteria (a)–(d) of the brief; passages that
  restructure content were read against `book/src/ch03_*.tex`.
- The uncommitted English 2.1 edit in `ch03_02.tex` (misconception box, "kostet es … zu zerlegen") was left as it was;
  F59 applies on top of it (its Now text was the working-tree state).

## Counts

| Severity | Flags | Applied | Not applied |
| --- | --- | --- | --- |
| should-fix | 43 | 43 | 0 |
| suggestion | 72 | 72 | 0 |
| **Total** | **115** | **115** | **0** |

Not applied by reason: (a) Now text gone: 0; (b) ambiguous relative pronoun: 0; (c) `\val`/`\SI`/label/`\ref`/`\term`
or number changed: 0; (d) meaning changed: 0; for OS: 0.

## Judgment notes

- **F62** (`ch03_02.tex`, benzene) and **F110** (`ch03_02_solutions.tex`): the English sets the value as a bare
  apposition after "three times the value for cyclohexene" / "three times the error …". The value is the threefold
  quantity (`s32-bz-3`, `s32-p2-3qe`), and that is what the English apposition, read as attached to the whole phrase,
  says. The proposals ("…, also \SI{…}"; "…, also bei \SI{…}") keep the value in the same place and only rule out the
  misreading as the single cyclohexene value or error. They do not change what the English says, so (d) does not
  apply: both applied. The English wording itself stays as it is (the checker's note for English 2.1).
- **F68** removes the closing dash of the inserted list ("– das Wasser, … das Thermometer."); in German the second
  dash falls away at the end of a sentence. Applied.
- **F22** ("die bei der Bildung von flüssigem Wasser freigesetzt worden wäre") renders "that liquid water would have
  released" without the subject/object ambiguity; same content. Applied.
- **F67** ("zwischen diesen beiden Temperaturen"): the sentence before names the two temperatures (table value at
  298 K, a reactor or cell at its own), as the English "between the two" intends. Applied.
- New relative or personal pronouns in proposals checked under (b): F43 ("die wir … bestimmt haben"), F51 ("die der
  Dampf abgäbe"), F56 ("das … besitzt"), F81 ("sie" = the specific heat capacity just named), F104 ("es" = the gas);
  none can point to two nouns or be read as both subject and object.

## Checks after applying

- Every Proposed text occurs exactly once in its file (script).
- Brace balance 0 in all ten edited files, as at HEAD; `\begin`/`\end` sequences identical to HEAD in every file
  (F26 changes only the punctuation inside `eqchain*`, comma to period).
- Line endings: every file keeps its own (CRLF; the opener LF; the mixed ones in the solutions files unchanged).
- `python -I tools\numbers_de.py ch03` (from `translations/de`): 10 files, 0 with problems (`\val` counts 102, 22, 68,
  169, 10, 98, 191, 43, 104, 3).
- Not built (the chapter lead runs build and gate).

## Per flag

| Flag | Where | Severity | Pattern | Result |
| --- | --- | --- | --- | --- |
| F1 | ch03_opener.tex:4–5 | suggestion | A | applied |
| F2 | ch03_opener.tex:11 | suggestion | H | applied |
| F3 | ch03_01.tex:8–11 | should-fix | D | applied |
| F4 | ch03_01.tex:14–15 | suggestion | A | applied |
| F5 | ch03_01.tex:35 | suggestion | F | applied |
| F6 | ch03_01.tex:36–38 | should-fix | B | applied |
| F7 | ch03_01.tex:50–52 | should-fix | B | applied |
| F8 | ch03_01.tex:55–57 | suggestion | A | applied |
| F9 | ch03_01.tex:65–68 | suggestion | B | applied |
| F10 | ch03_01.tex:70–71 | suggestion | B | applied |
| F11 | ch03_01.tex:77–79 | suggestion | B | applied |
| F12 | ch03_01.tex:87–88 | suggestion | B | applied |
| F13 | ch03_01.tex:121–122 | suggestion | B | applied |
| F14 | ch03_01.tex:139–141 | suggestion | A | applied |
| F15 | ch03_01.tex:151–152 | should-fix | C | applied |
| F16 | ch03_01.tex:164–165 | suggestion | B | applied |
| F17 | ch03_01.tex:165–168 | should-fix | B | applied |
| F18 | ch03_01.tex:183–186 | should-fix | B | applied |
| F19 | ch03_01.tex:193–194 | suggestion | B | applied |
| F20 | ch03_01.tex:198–199 | suggestion | D | applied |
| F21 | ch03_01.tex:220–223 | should-fix | D | applied |
| F22 | ch03_01.tex:242–243 | suggestion | H | applied |
| F23 | ch03_01.tex:253–254 | suggestion | H | applied |
| F24 | ch03_01.tex:261–262 | should-fix | E | applied |
| F25 | ch03_01.tex:263–264 | suggestion | D | applied |
| F26 | ch03_01.tex:281–286 | should-fix | E | applied |
| F27 | ch03_01.tex:317–318 | suggestion | H | applied |
| F28 | ch03_01.tex:330–332 | should-fix | A | applied |
| F29 | ch03_01.tex:338–340 | should-fix | H | applied |
| F30 | ch03_01.tex:348–349 | should-fix | D | applied |
| F31 | ch03_01.tex:364 | suggestion | D | applied |
| F32 | ch03_01.tex:402–404 | suggestion | H | applied |
| F33 | ch03_02.tex:7–9 | should-fix | C | applied |
| F34 | ch03_02.tex:11–12 | suggestion | A | applied |
| F35 | ch03_02.tex:19–20 | should-fix | B | applied |
| F36 | ch03_02.tex:32–33 | suggestion | D | applied |
| F37 | ch03_02.tex:41–42 | suggestion | A | applied |
| F38 | ch03_02.tex:47–48 | suggestion | B | applied |
| F39 | ch03_02.tex:104–105 | suggestion | A | applied |
| F40 | ch03_02.tex:108–111 | should-fix | B | applied |
| F41 | ch03_02.tex:135–136 | suggestion | F | applied |
| F42 | ch03_02.tex:158–159 | suggestion | B | applied |
| F43 | ch03_02.tex:185–187 | should-fix | C | applied |
| F44 | ch03_02.tex:204–205 | suggestion | E | applied |
| F45 | ch03_02.tex:228–230 | should-fix | B | applied |
| F46 | ch03_02.tex:238–241 | should-fix | C | applied |
| F47 | ch03_02.tex:248–249 | suggestion | B | applied |
| F48 | ch03_02.tex:264 | suggestion | D | applied |
| F49 | ch03_02.tex:275 | suggestion | A | applied |
| F50 | ch03_02.tex:288–289 | suggestion | E | applied |
| F51 | ch03_02.tex:303–304 | should-fix | B | applied |
| F52 | ch03_02.tex:306–307 | suggestion | B | applied |
| F53 | ch03_02.tex:319 | should-fix | B | applied |
| F54 | ch03_02.tex:333–334 | should-fix | B | applied |
| F55 | ch03_02.tex:337 | should-fix | B | applied |
| F56 | ch03_02.tex:345–346 | suggestion | B | applied |
| F57 | ch03_02.tex:357–360 | should-fix | B | applied |
| F58 | ch03_02.tex:362–363 | suggestion | B | applied |
| F59 | ch03_02.tex:389–390 | should-fix | C | applied |
| F60 | ch03_02.tex:393–394 | suggestion | H | applied |
| F61 | ch03_02.tex:401–402 | should-fix | B | applied |
| F62 | ch03_02.tex:421–422 | should-fix | B | applied |
| F63 | ch03_02.tex:430–432 | suggestion | C | applied |
| F64 | ch03_03.tex:4–5 | suggestion | A | applied |
| F65 | ch03_03.tex:10–12 | suggestion | E | applied |
| F66 | ch03_03.tex:12–13 | should-fix | D | applied |
| F67 | ch03_03.tex:16–18 | should-fix | H | applied |
| F68 | ch03_03.tex:26–27 | suggestion | A | applied |
| F69 | ch03_03.tex:33–35 | suggestion | B | applied |
| F70 | ch03_03.tex:43–44 | should-fix | C | applied |
| F71 | ch03_03.tex:45–46 | suggestion | B | applied |
| F72 | ch03_03.tex:48–49 | suggestion | E | applied |
| F73 | ch03_03.tex:53–54 | suggestion | A | applied |
| F74 | ch03_03.tex:78–80 | suggestion | F | applied |
| F75 | ch03_03.tex:90–92 | suggestion | B | applied |
| F76 | ch03_03.tex:94 | should-fix | B | applied |
| F77 | ch03_03.tex:152–153 | suggestion | G | applied |
| F78 | ch03_03.tex:160–161 | suggestion | B | applied |
| F79 | ch03_03.tex:166–167 | suggestion | C | applied |
| F80 | ch03_03.tex:171 | suggestion | D | applied |
| F81 | ch03_03.tex:176–177 | should-fix | H | applied |
| F82 | ch03_03.tex:179–180 | should-fix | E | applied |
| F83 | ch03_03.tex:191–192 | suggestion | B | applied |
| F84 | ch03_03.tex:229–231 | should-fix | C | applied |
| F85 | ch03_03.tex:238 | suggestion | B | applied |
| F86 | ch03_03.tex:239–240 | suggestion | C | applied |
| F87 | ch03_03.tex:241–242 | suggestion | H | applied |
| F88 | ch03_03.tex:249–250 | should-fix | B | applied |
| F89 | ch03_03.tex:258–259 | suggestion | B | applied |
| F90 | ch03_03.tex:263–265 | suggestion | B | applied |
| F91 | ch03_03.tex:278–280 | should-fix | D | applied |
| F92 | ch03_03.tex:303–304 | should-fix | B | applied |
| F93 | ch03_03.tex:366–370 | should-fix | B | applied |
| F94 | ch03_03.tex:373 | suggestion | B | applied |
| F95 | ch03_03.tex:378 | suggestion | A | applied |
| F96 | ch03_03.tex:447–448 | suggestion | B | applied |
| F97 | ch03_03.tex:449–451 | suggestion | E | applied |
| F98 | ch03_03.tex:461–463 | suggestion | D | applied |
| F99 | ch03_03.tex:465–466 | suggestion | B | applied |
| F100 | ch03_01_practice.tex:14–17 | suggestion | B | applied |
| F101 | ch03_01_practice.tex:27–29 | suggestion | B | applied |
| F102 | ch03_01_practice.tex:38–39 | suggestion | E | applied |
| F103 | ch03_01_practice.tex:46–50 | should-fix | E | applied |
| F104 | ch03_01_practice.tex:62–64 | suggestion | C | applied |
| F105 | ch03_01_solutions.tex:12 | suggestion | B | applied |
| F106 | ch03_02_practice.tex:40–41 | should-fix | E | applied |
| F107 | ch03_02_practice.tex:44–46 | suggestion | E | applied |
| F108 | ch03_02_solutions.tex:53–54 | should-fix | C | applied |
| F109 | ch03_02_solutions.tex:99–100 | should-fix | A | applied |
| F110 | ch03_02_solutions.tex:118–121 | should-fix | B | applied |
| F111 | ch03_03_practice.tex:23–25 | should-fix | B | applied |
| F112 | ch03_03_solutions.tex:50 | suggestion | B | applied |
| F113 | ch03_03_solutions.tex:83–84 | suggestion | D | applied |
| F114 | ch03_03_solutions.tex:110 | suggestion | B | applied |
| F115 | ch03_03_solutions.tex:132–133 | suggestion | B | applied |
