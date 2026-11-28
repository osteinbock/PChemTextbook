# Disposition of ChatGPT's review of the built Indonesian pilot (ID-F2, 2026-11-26)

Fixer: ID-F2, Claude Opus 5.5 (`claude-opus-5-5`), a fresh agent; role model `translations/es/agents/fixer_es.md`.
Review: `checks/review_pilot_gpt.md` (ID-01 to ID-17, plus unnumbered notes), of `id_pilot.pdf` built 13:04. Suggestions
only: each claim checked against the PDF, the Indonesian source and the English 2.1.1 before acting. OS approved this
pass with a fixed scope: ID-04, ID-14, the cover title on one line (his own change), real local layout or build items,
wording to the native reader (`checks/questions_id.md` Part B, items 26–34), English-source items to the orchestrator's
English 2.2 list (`work/v22/candidates_english.md`), and a split-decimal check. No commits.

## One row per item

| Item | Verdict | What changed, where | Reason |
| --- | --- | --- | --- |
| ID-01 relative uncertainty and the absolute value | English source; not changed in Indonesian | none; for the English 2.2 list | The Indonesian says what the English says (`book/compute/make_constants.py`, the constants-page note). The definition is OS's own wording; a change must come from the English and propagate. |
| ID-02 1/286,0 K grouping; (T/300 K)^n in L10.29 and the L10.26 solution | English source; not changed in Indonesian | none; for the English 2.2 list | The same constructions are in `book/src/ch10_04_solutions.tex` and `ch10_04_practice.tex`; the Indonesian follows them. |
| ID-03 L10.25(b) 9,07 against 9,08 | English source; not changed in Indonesian | none; for the English 2.2 list | The value comes from `book/compute/ch10/ch10_04.py` through `\val`; no number is typed in a translation. |
| ID-04 comma after *sekaligus* | fixed | comma removed: *… untuk versi PDF dan HTML sekaligus dapat memakan waktu beberapa jam* | `src/frontmatter_instructors.tex:35`; the comma separated subject and predicate. |
| ID-05 opening sentence of the preface | wording; not applied | question 26 | For the native reader. |
| ID-06 *hitungan pemakaian* | wording; not applied | question 27 | For the native reader. |
| ID-07 heading 10.4.1 | wording; not applied | question 28 (with item 23) | For the native reader. |
| ID-08 heading 10.4.2 | wording; not applied | question 29 | For the native reader. |
| ID-09 heading 10.4.4 | wording; not applied | question 30 (with item 23) | For the native reader. |
| ID-10 word order in L10.28 | wording; not applied | question 31 | For the native reader. |
| ID-11 parallel-pathway sentence | wording; not applied | question 32 | For the native reader; the sentence is correct since E6. |
| ID-12 *mengerjakan penelitian pascasarjananya* | wording; not applied | question 33 | For the native reader. |
| ID-13 *cakupan oksigen* | wording; not applied | question 34 (with item 24) | For the native reader. |
| ID-14 *Penge-/tahuan Prasyarat* across columns | fixed | `\mbox{\emph{Pengetahuan Prasyarat}}`: the feature label cannot be hyphenated or broken | `src/frontmatter_preface.tex:49`. Now the whole label opens the right column of p. 6 (iv). The cost: the last line of the left column, *Setiap bab dibuka dengan Mengapa Ini Penting dan*, is set loose (one new underfull line, badness 3158; 21 underfull in all, 20 before). Readable; accepted. |
| ID-14, second part: *ca-/kupan* (p. 8), *memi-/liki* (p. 12) across columns | not fixed; listed | none | Legal hyphenation of ordinary words; the review calls them optional and advises against manual breaks before the wording is settled. Pagination polish for the full-book pass. |
| ID-15 loose interword spacing (T10.10 on p. 16, L10.24–25 on p. 17, T10.11 solution on p. 18) | not fixed; listed | none | Real, but not a local one-line repair: the unit-bearing values (`\SI`) are unbreakable boxes in a narrow column, and the English pages (`book/book_print.pdf` p. 574, P10.29, C10.11) are loose the same way, less so. A fix means a display or ragged lines inside one item, a layout choice for the full-book pass, not for this pilot. All lines are readable. |
| ID-16 bilingual index unfinished | not fixed; listed (already disclosed) | none | Rule R58g already says `tools/index_forms.py` is a stub; an open pilot deliverable, not a local fix. |
| ID-17 "agree within 1.2" (91.9 and 93.1) | English source; not changed in Indonesian | none; for the English 2.2 list | `book/src/ch10_04_solutions.tex` says "agree within"; the Indonesian *sesuai dalam batas* follows it. |
| Slope/energy apposition (`book/src/ch10_04.tex` about l. 118) | English source | none; for the English 2.2 list | The review confirms the Indonesian keeps E_a and −E_a/R apart. |
| NO + O2 minimum near 600 K | English source; no error claimed | none; for the English 2.2 list | The review says it is not a science error; any clarification is English prose. |
| PDF author field empty | not fixed; English pipeline | none | The English `book/book_print.pdf` has an empty author field too (checked); the pipelines are the English one's. |
| Citation with the English DOI | for OS (already open) | none | Already on OS's list (for-OS item 2 of the language check). |
| Screen-reader listening test | for the native reader | none | Already Part B item 19. |
| Items "not to be reopened" (Psi4 1.11, CC BY deed wording, English names, PILOT mark, blank verso) | agreed; nothing to do | none | They match the rules (R1a and others). |
| Cover title on one line (OS) | done | `strings_id.COVER_LINES`: `"PHYSICAL CHEMISTRY": "KIMIA FISIK"` (was two keys, KIMIA / FISIK); `cover/make_cover_id.py` sets it as one line and leaves the second English title line out (as the Chinese cover), so no gap opens above the three subtitle lines; the glossary row (`spec/strings_glossary_id.md` §1c) updated to match | Seen in MuPDF and Poppler: KIMIA FISIK on one line at the English title position, the three subtitle lines right under it, the PILOT mark unchanged; cover PDF/UA-2 PASS. |
| Split decimals in the MathML structure tree (OS's item 7) | checked | new read-only tool `tools/mathml_decimals_id.py` (the Chinese `mathml_decimals_zh.py`, whole-decimal count also for the comma) | Comma build (`id_pilot.pdf`, the reviewed one): **0 split** decimals, 225 decimals held whole in one `<mn>` (for example `<mn>286,0</mn>`): ChatGPT's count confirmed. Point build (`id_pilot_point.pdf`): **225 split points** (`<mn>286</mn><mo>.</mo><mn>0</mn>`), 0 whole, the same defect ZH-F2 found in Chinese (luamml 0.9.3 makes every math `.` an operator; only a comma between digits is joined). Not fixed here (outside this pass's scope): the Chinese fix, `translations/zh/zh_mathml_decimal.lua` loaded from `opchem-zh.sty` before luamml, is generic and could be copied into `opchem-id.sty` once it has passed its own gate; the English 2.1.1 release, also a point build, was checked read-only by ZH-F2 (not repeated here). The printed page is not affected. |

## Build and gate

`build.lock` taken 13:51, deleted at the end. Logs: `build_f2_log.txt`, `gate_f2_log.txt`, `build_f2_point_log.txt`,
`gate_f2_point_log.txt` (UTF-16). The cover was rebuilt (its generator and `strings_id.py` changed).

| Build | Result |
| --- | --- |
| comma, `id_pilot` (19 pp., SHA-256 `4726d8e1…823d`) | **GATE PASSED**: veraPDF UA-2 PASS (book and cover), `/Lang id`, PILOT mark pass (artifact; contrast ≥ 5.47:1; HTML mark), axe 88 runs 0 violations, reflow 0 overflow, numbers 0 problems, HTML digit groups 0, labels 0 differ, fallbacks 0, English left 0; 0 overfull, 21 underfull boxes; `collisions_id.py` 0 candidates |
| point, `id_pilot_point` (19 pp., `cd7c2b2a…bc2e`) | **GATE PASSED**: the same, plus PDF and HTML digit groups 0 |

Cover: `cover/cover_id.pdf` (`cf296f7e…991f`). By eye, at 110 dpi in MuPDF (PyMuPDF) and Poppler (`pdftoppm` 24.04): the
cover; p. 6 (iv, ID-14); p. 8 (vi, ID-04, the comma gone, the paragraph's breaks otherwise as before). Page images in the
scratchpad only. The review's hash (`d287ca74…`) names the PDF before this pass.

## Open after this pass

- For the orchestrator's English 2.2 list: ID-01, ID-02 (both constructions), ID-03, ID-17, the slope/energy
  apposition, the NO + O2 minimum, the empty PDF author field (English pipeline).
- For OS: whether to copy the Chinese MathML-decimal fix into the Indonesian point build (225 splits); the citation
  with the English DOI (already open).
- For the native reader: Part B items 26–34 (`checks/questions_id.md`).
- For the full-book layout pass: loose lines in the solutions (ID-15), ordinary hyphenated words across columns
  (p. 8 *ca-/kupan*, p. 12 *memi-/liki*), the bilingual index (ID-16, R58g).
