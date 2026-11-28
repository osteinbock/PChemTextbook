# ES-A report: Spanish Chapters 0–13, version 2.1.1 (2026-11-25)

Agent ES-A (Claude Opus 5.5, `claude-opus-5-5`, high effort), brief `work/v211/translation_passes.md`. Every change is
listed in `work/v211/changelog/ES-A.md`. Nothing committed.

## Items done

- **T01–T07, T10** (with the 12.2 and P12.10 sites): all applied as the review proposes, wording adjusted only where
  the proposal left a repeated verb ("confundirla … confunde") or a tautology. T04 is in the 5.3 Idea clave, which
  the chapter summary repeats, so the summary changes with it. T08 and T09 are in Chapters 21 and 27 (ES-B).
- **L01 desplegamiento**: 26 tokens in 3.3 (text, caption, practice, solution), 4.2 (practice, solutions) and the 3.3
  long description, including the Δ_unf gloss "(unf, del inglés *unfolding*: desplegamiento)". No other chapter uses
  the word. **Term-base row for ES-X**: unfolding (of a protein) → *desplegamiento*; enthalpy of unfolding →
  *entalpía de desplegamiento*; Δ_unf explained once in 3.3; also the estilo_es §6a row "Δ_unf … OPEN (native)" can
  record *desplegamiento* (the back matter's `strings_back.py` already uses it).
- **L02, L03, L04, L18** applied; L02 also in the Fig. 8.4 long description (same phrase; alt text kept at its
  length limit). L05 does not exist; L06–L16 are in Chapters 15–25; L17 is back matter.
- **N05, N12, N14** applied (N05 with the review's optional smoothing "El aire que usted inhala en cada inspiración").
- **Regional**: gasóleo → combustible diésel (2.4, two sites), encimera → superficie de la cocina (4.1), barandilla →
  baranda (9.3). The Hund line is in 18.4 (ES-B).
- **Perplexity (0.2, 0.3)**: all four applied; "defendibles" only in the Idea clave (the solutions' "elección
  defendible" is a different, correct use and stays).
- **Calque pass**: 23 changes in 17 files (paying, costing, deserving, buying, "más arriba", "debe empezar",
  "cuesta trabajo" read as "is hard"); natural metaphors kept (list in the changelog).
- **Caption pass**: 109 of 141 captions rewritten by the rules; every `\val`, `\SI`, `\ref`, math span and digit
  checked unchanged per caption by script, and every finding sentence unchanged. Short table title phrases kept.

## Gates

Built and gated in five chapter-group jobs (`build_es.ps1 -Chapters 0,1,2 -Job es_v211a_0_1_2` and so on, then
`gate_es.ps1` with the same arguments; one build at a time; 2.6 h in all on the shared CPU). All PASS: PDF/UA-2,
axe 0, reflow 0 FAIL, numbers, numbering, 0 English fallbacks, English left 0 hits. 0 overfull boxes in every print
log. Evidence: `translations/es/build/gate/es_v211a_*`.

| Jobs | Gate |
| --- | --- |
| es_v211a_0_1_2, es_v211a_3_4_5, es_v211a_6_7_8, es_v211a_9_10_11, es_v211a_12_13 | PASS (each) |

**Pages** (chapter body, before = the 2.1 chapter builds `es_fixNN.pdf`, which match the 2.1 book): unchanged in
every chapter: 0: 15, 1: 19, 2: 20, 3: 15, 4: 24, 5: 20, 6: 21, 7: 27, 8: 21, 9: 17, 10: 29, 11: 20, 12: 13, 13: 23.

## Files changed (66, under `translations/es/`)

src: ch00_01, ch00_02, ch00_03, ch00_03_solutions, ch01_01–ch01_04, ch02_01–ch02_05, ch03_01, ch03_02, ch03_03,
ch03_03_practice, ch03_03_solutions, ch04_01, ch04_02, ch04_02_practice, ch04_02_solutions, ch04_03, ch04_04,
ch05_01, ch05_03, ch05_03_practice, ch05_04, ch06_01, ch06_02, ch06_03, ch06_03_solutions, ch06_04, ch07_01–ch07_05,
ch07_04_solutions, ch07_05_practice, ch07_05_solutions, ch08_01–ch08_04, ch09_02, ch09_03, ch10_01–ch10_05,
ch11_01–ch11_03, ch12_01, ch12_02, ch12_02_solutions, ch13_01–ch13_04 (all `.tex`); strings: ch03_03.py, ch06_02.py,
ch07_02.py, ch08_03.py. No macros file changed. Also `work/v211/changelog/ES-A.md` and this report.

## For OS / the orchestrator

- ES-X: add the term-base row for *desplegamiento* (above) and close the §6a Δ_unf row.
- The English carry-over will touch some captions I restructured (Fig. 7.12, S03; Fig. 9.4, "picaduras"): the
  carry-over translator must edit the new sentence form, not the 2.1 form.
- Short table title phrases were left as they are; say if the caption rule should cover them too.
