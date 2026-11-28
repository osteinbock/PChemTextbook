# Report, ES-C1 (English 2.1.1 carried into Spanish Chapters 0–8), 2026-11-25

Brief `work/v211/carry_over.md`. Opus 5.5 (claude-opus-5-5). Record: `translations/es/checks/v211_changes.md` (section
"Chapters 0–8 (ES-C1)", with gates); changelog `work/v211/changelog/ES-C1.md`.

## Carried

17 of 17 English changes in Chapters 0–8: T1's 14 rows (S01 ×4, S02, S03, N06, N13, N15, the p. 99 sentence, four
equation layouts) and F's three Chapter 4 rows (Fig. 4.7 adiabat labels, its long description, N08 alt text of
Fig. 4.5). Figs. 7.6 and 7.9 (photos) need nothing; Chapter 8 has no English change. Every `\val`, `\SI`, `\ref`,
`\label`, `\term` count equals the English (script); the S03 fix went into ES-A's new caption form.

## Gates

es_v211c1_0_1_2, es_v211c1_3_4_5, es_v211c1_6_7: GATE PASSED (PDF/UA-2, axe 0 violations, reflow FAIL 0, numbers 0,
labels 0 differ, 0 fallbacks, English left 0). One overhang (Chx1.Sx3), the same as ES-A's baseline, untouched text.
Pages unchanged: 0: 15, 1: 19, 2: 20, 3: 15, 4: 24, 5: 20, 6: 21, 7: 27.

## Files changed

- `translations/es/src/ch00_01.tex`, `ch00_02.tex`, `ch01_02.tex`, `ch01_02_solutions.tex`, `ch02_04.tex`,
  `ch03_03.tex`, `ch05_03.tex`, `ch06_02.tex`, `ch07_02.tex`, `ch07_05.tex`
- `translations/es/strings/ch04_03.py`, `translations/es/strings/ch07_04.py`
- `translations/es/checks/v211_changes.md` (new; ES-C2 appended its section), `work/v211/changelog/ES-C1.md`, this report

## Notes

- Fig. 4.7: the Spanish labels are longer, so "adiabática, el gas se enfría" is on two lines and "adiabática, el gas
  se calienta" on three, moved and at 7 pt instead of 7.5 pt, to stay clear of the curve, the tick at 2 bar and the
  label 4 (preview `translations/es/build/look/es_ch04_03_cycle.png`).
- N08 alt text: 159 characters (runner warns above 150; English 160).
- The Edit tool had normalized the mixed CRLF/LF line endings of `ch01_02.tex` (ES-A's caption lines are LF); restored,
  so the diff shows only the two changed lines.
- Nothing for OS.
