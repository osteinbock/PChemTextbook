# DE-C report: German caption pass, version 2.1.1 (2026-11-25)

Agent DE-C (Claude Opus 5.5, `claude-opus-5-5`, high effort), brief `work/v211/translation_passes.md` item 5 for
German (OS's approval 2026-11-25T12:40, `process_diary_v2.md`). Every change is listed in
`work/v211/changelog/DE-C.md` (one row per caption, old and new text). Nothing committed. No English change carried.

## What was done

- **All 275 German captions read** (`translations/de/src/ch*.tex`; the strings files hold no captions, only alt
  texts and long descriptions, so none of them changed). **260 rewritten**, 15 already met the rule and stay
  (single-sentence table titles, captions whose details were already short full sentences).
- Rules applied: the first, finding sentence unchanged; the details as short full sentences with a verb ("Die Kurve
  zeigt …", "Aufgetragen ist … gegen …", "Die Tabelle nennt …"); legend fragments turned into sentences ("Die
  durchgezogene Kurve ist die Adiabate, die gestrichelte die Isotherme."); semicolons only between full clauses and
  none left in the details of a rewritten caption; parameter lists with commas; detail sentences at most about
  25 words (five have 26, none more). Two unchanged captions (0.1, 2.1) keep one semicolon each between two full
  clauses, as the rule allows. Short line-style parentheses ("(gestrichelt)", "(Kreise, durchgezogen)") and
  "Schema, nicht maßstabsgetreu." kept.
- Two bare decimal lists that took semicolons ("bei 1,02; 2,04 und 3,07 h" in 10.2; the four fluctuations in 26.1)
  now carry a unit at each number or name the curve for each value; no other value touched.
- Checked by script for each caption: every `\val` key, `\SI`/`\num`, `\ref`, `\label`, math span and typed digit
  unchanged as a multiset, and the finding sentence identical. Source line endings (CRLF or LF per file) kept.
- **Counts over all 275 captions** (math and values counted as one word): semicolons 259 → 21 (all in unchanged
  finding sentences or between two full clauses), colons 96 → 10 (finding sentences and ratios such as 1:3:3:1);
  median longest sentence per caption 29 → 21 words; captions with a sentence over 25 words 183 → 43 (all of them
  finding sentences, which the rule leaves alone).
- **Rule recorded** in `translations/de/spec/stil_de.md` §7 (2026-11-25, OS 12:40), replacing the legend-colon rule
  of 2026-11-24.

## Gates

All 28 chapters were built and gated (print and HTML) in chapter groups, one build at a time: `build_de.ps1
-Chapters … -Job de_c_a|b|c|d` and `gate_de.ps1` with the same arguments (logs in the session scratchpad).

| Job | Chapters | veraPDF UA-2 | /Lang | axe | reflow | numbers | fallbacks | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| de_c_a | 0–6 | PASS | de-DE | 0 of 236 runs | FAIL 0 | 0 | 0 | PASSED |
| de_c_b | 7–12 | PASS | de-DE | 0 of 200 | FAIL 0 | 0 | 0 | PASSED |
| de_c_c | 13–19 | PASS | de-DE | 0 of 228 | FAIL 0 | 1 file (ch17_02) | 0 | FAILED: numbers |
| de_c_19 | 19 (after a trim) | PASS | de-DE | 0 of 48 | FAIL 0 | 0 | 0 | PASSED |
| de_c_d | 20–27 | PASS | de-DE | 0 of 252 | FAIL 0 | 0 | 0 | PASSED |

**Chapter 17 is not my failure and cannot pass before the carry-over.** Lead F merged the new English Fig. 17.6
into `book/` (commit 5749b73d, 13:44). Since then (1) the German figure runner stops on ch17_02 (three new figure/CSV
strings and the long description of the six-panel figure have no German yet), so group C was built with
`-NoFigures`, using the 2.1 German figure files; (2) `numbers_de` misses two `\val` keys that are new in the English
caption of 17.6 (`s172-f4-ax-3p`, `s172-f4-ax-4f`). Both belong to the English carry-over; the same failure occurs
without the caption pass. Everything else in Chapters 13–19 passes.

**Pages before → after**: each chapter's span in the German 2.1 book (`de_book_print.pdf`, 730 pp.) against the
same span in the chapter builds (the chapter build lays a chapter out exactly as the book does; checked on Chapter 0,
section offsets identical). **All 28 chapters unchanged, 572 → 572 chapter pages**, so the book stays at 730 pp. as
far as the caption pass goes. Chapter 19 first came out one page longer (23 → 24, five lines spilling at its end);
five of its captions were tightened (still full sentences by the rule) and it is 23 again.

English changes merged into `book/` during the pass (lead T1 Chapters 0–8, lead F figures) were not carried; the
German builds used the current English values and labels, and the numbers check passed for every chapter except 17.

## Files changed

- `translations/de/src/ch*.tex`: 101 section files of Chapters 0–27 (captions only; 1446 lines in, 1353 out).
- `translations/de/spec/stil_de.md` §7 (new caption rule).
- `work/v211/changelog/DE-C.md` (260 rows), this report.
- No strings file changed. Build outputs `translations/de/de_c_{a,b,c,d,19}.*` and `build/html_de_c_*` are
  untracked.

## For OS

1. `translations/de/agents/translator_de.md` (v1.1) still says lists of decimal numbers take semicolons ("bei 1,02;
   2,04 und 3,07 h"). The new stil_de.md §7 says that for captions the caption rule wins; the role file itself is
   outside my files and unchanged. Suggest aligning it when the role files are next edited.
2. The caption of Fig. 17.6 (`ch17_02.tex`) and of Fig. 9.4 ("Einzelne Löcher") were restructured by the rule but
   keep their 2.1 content; the English carry-over (17.6 six panels; 9.4 "pits" → grooves) replaces their content
   later and should follow §7.
3. The English carry-over translators should write new or changed German captions by §7 from the start.
