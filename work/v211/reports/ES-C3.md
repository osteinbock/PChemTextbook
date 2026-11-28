# ES-C3 report: English 2.1.1 carried into Spanish Chapters 14–27 (2026-11-25)

Agent ES-C3 (Claude Opus 5.5, `claude-opus-5-5`), brief `work/v211/carry_over.md`. Rows: `work/v211/changelog/ES-C3.md`;
details (English change, Spanish old → new) and gate table: `translations/es/checks/v211_changes.md`, section
"Chapters 14–27 (ES-C3)". Nothing committed.

## Carried

56 of 56 English rows (T2 Chapters 14–16: 6; T3: 40; F Chapters 15 and 17: 10). Four need no Spanish edit (Fig. 15.5
arrows, F's two code rows of Fig. 17.6, N16's code comment). Applied to ES-B's current wording in 16.1, the Fig. 17.6
and 18.2 captions, 25.2 and 27.1. Equation layouts copied from English (17.2, 18.6, p. 298, p. 370, p. 468, p. 478,
26.11, 27.4, p. 507). Figure strings: `ch17_02.py` (panel title “3p$_z$, en corte”, two CSV cells, alt text, long
description), `ch18_02.py` (*parámetro de carga efectiva*), `ch20_03.py`, `ch26_01.py`; `compute/run_es.py` passes,
previews checked. Counts of `\val`, `\SI`, `\ref`, `\label`, `\term`, `\begin`, `\` etc. move with the English.

Orchestrator additions: the Fig. 17.6 caption gives each axis reach with its own $a_0$ (no bare decimal list in the
comma build); OS's two 24.3 titles (“Olvidar un pulso”, “¿Con qué rapidez olvida la sustancia gris un pulso?”), also in
`checks/ch24/titles.md` and `checks/titles_all.md`.

## Gates

| Job | Gate | Pages before → after |
| --- | --- | --- |
| es_v211c3_14_15_16 | PASS | 14: 22 → 22, 15: 19 → 19, 16: 17 → 17 |
| es_v211c3_17_18_19_20 | PASS | 17: 19 → 19, 18: 20 → 20, 19: 22 → 22, 20: 23 → 23 |
| es_v211c3_22_23 | PASS | 22: 27 → 27, 23: 16 → 16 |
| es_v211c3_24_25 | PASS | 24: 15 → 15, 25: 22 → 22 |
| es_v211c3_26_27 | PASS | 26: 17 → 17, 27: 12 → 12 |

Every job: PDF/UA-2 PASS, /Lang es, axe 0 violations, reflow FAIL 0 (three old overhangs, untouched passages), numbers
0 problems, labels 0 differ, 0 English fallbacks, 0 English left, Spanish pass 0 problems, 0 overfull boxes. No
LaTeXML run stalled.

## Chapter 22 (26 → 27 pages in ES-B's pass)

Page 27 holds only the last two lines of R22.14. The chapter was full to its last line in 2.1; ES-B's caption pass
lengthened several captions (first shift on p. 13, Fig. 22.5 caption 4 → 5 lines; then Table 22.4, Figs. 22.7–22.9,
Table 22.5), and the text ends about two lines later. Not a defect; not page parity. Not rewritten.

## Files changed

`translations/es/src/`: ch14_01, ch14_04, ch14_04_practice, ch15_03, ch15_03_solutions, ch16_01, ch17_01, ch17_02,
ch18_01_practice, ch18_02, ch18_02_practice, ch18_04, ch19_04, ch22_02, ch23_03, ch24_02, ch24_02_solutions, ch24_03,
ch25_01, ch25_02, ch25_03, ch26_02, ch27_01, ch27_02 (`.tex`); `translations/es/strings/`: ch17_02.py, ch18_02.py,
ch20_03.py, ch26_01.py; `translations/es/checks/`: v211_changes.md (appended), ch24/titles.md, titles_all.md;
`work/v211/changelog/ES-C3.md`; this report.

## For OS

- ES-C2's line in `v211_changes.md` says the Chapter 14–16 rows of T2 are ES-B's; they were carried here (my section
  says so).
- Spanish word choices worth a native look: *parámetro de carga efectiva* (Fig. 18.2), “3p$_z$, en corte” (Fig. 17.6
  panel), *núcleo ajeno al grupo* (24.2).
