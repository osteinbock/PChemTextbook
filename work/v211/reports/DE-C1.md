# DE-C1 report: English 2.1.1 carried into German Chapters 0–13 (2026-11-25)

Agent DE-C1 (Claude Opus 5.5, `claude-opus-5-5`), brief `work/v211/carry_over.md`. Nothing committed.

- **Carried: 36 of 36** English changes (T1 14; T2 19 of 20 Chapter 9–13 rows, the 20th an unchanged source line;
  F 3: Fig. 4.7 labels and long description, N08). Figs. 7.6, 7.9 and Chapter 8 need nothing. Counts of `\val`,
  `\SI`, `\ref`, `\label`, `\term` per changed file follow the English. Rows: `work/v211/changelog/DE-C1.md`;
  old → new: `translations/de/checks/v211_changes.md` (DE-C2 appends its section).
- **Gates:** 0–6 GATE PASSED, 7–12 GATE PASSED; 13 print built (24 → 24 pp., 0 overfull), HTML and gate stopped at
  the orchestrator's request before the whole-book build.
- **Pages:** 0–6 and 8–13 unchanged. Chapter 7 came out 28 → 29 (the Fig. 7.12 caption gained a line); reworded
  afterwards („deren Gefälle mit |z₊z₋| wächst“, shorter than 2.1), not rebuilt.
- **After the gates, not rebuilt:** 3.3 display set to 3 lines (the 2-line English layout was 307 px in the 298 px
  HTML column, a new overhang); the 7.12 caption above. The whole-book gate covers both.
- **German choices for OS:** Fig. 4.7 labels „Adiabate, Gas wird kälter“ / „Adiabate, Gas wird wärmer“ (moved, 7 pt);
  Fig. 9.4 „Furchen“ for grooves; 11.1 new sentence uses „Übergangszustand“ and „Reaktionskoordinate“ (term base).

## Files changed (all under `translations/de/`)

src/ch00_01.tex, ch00_02.tex, ch01_02.tex, ch01_02_solutions.tex, ch02_04.tex, ch03_03.tex, ch05_03.tex, ch06_02.tex,
ch07_02.tex, ch07_05.tex, ch09_01_practice.tex, ch09_02.tex, ch09_03.tex, ch09_03_practice.tex, ch10_01.tex,
ch10_05_solutions.tex, ch11_01.tex, ch11_02.tex, ch11_02_solutions.tex, ch11_03.tex, ch12_02.tex, ch13_01.tex,
ch13_02.tex; strings/ch04_03.py, ch07_04.py, ch10_01.py; checks/v211_changes.md (new). Outside: work/v211/changelog/DE-C1.md,
work/v211/reports/DE-C1.md. (ch00_01.tex also carries the orchestrator's checker-flag edit; ch01_03, ch08_01, ch08_03,
ch12_01 are the orchestrator's, not mine.)
