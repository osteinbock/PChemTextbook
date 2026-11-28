# DE-C2 report: English 2.1.1 carried into German Chapters 14–27 (2026-11-25)

Agent DE-C2 (Claude Opus 5.5, `claude-opus-5-5`). Brief `work/v211/carry_over.md`. Rows: `work/v211/changelog/DE-C2.md`;
details (English change, old → new): `translations/de/checks/v211_changes.md`, section "Chapters 14–27 (DE-C2)".
Nothing committed.

## Summary

- **English changes carried: 56 of 56** changelog rows (T2 Chapters 14–16: 6; T3: 40; F Chapters 15 and 17: 10).
  47 needed German edits; 9 needed none (P14.26 and the 16.1 split were already right in German; Fig. 15.5 arrows,
  the ch17_02 script internals, its new number-only values and the 4f label/cell, and a code comment follow from the
  English script).
- Fig. 17.6: new caption and text sentence (stil_de.md §7: axis reaches written with $a_0$ at each value), new strings
  (panel title, two CSV cells, alt text, long description). The Chapter 17 numbers check now passes.
- One German-only layout difference: in 25.3 the q_ortho line keeps its break, since with „ungerade“ the joined line
  widened the HTML page at 320 px (gate FAIL); q_para is joined as in English.
- Counts of `\label`, `\ref`, `\val`, `\term`, `\SI`, `\begin`, `\eqbreak` equal the English in every changed file;
  `numbers_de` passes for all changed chapters.

## Gates

| Job | Chapters | Result |
| --- | --- | --- |
| de_c2_a | 14, 15, 17, 18, 19, 20 | GATE PASSED (veraPDF UA-2 PASS, de-DE, axe 0/200, reflow FAIL 0, numbers 0, fallbacks 0) |
| de_c2_b | 22–27 | GATE FAILED: axe, reflow, only on the 25.3 page (joined q_ortho); 22–24, 26, 27 clean |
| de_c2_c | 25 (after the fix) | GATE PASSED (axe 0/48, reflow FAIL 0, OVERHANG 0) |

No overfull box in any print log. Chapter 16 has no change and was not rebuilt.

## Pages (chapter body, before = DE-C's builds de_c_c, de_c_19, de_c_d)

14: 23 → 23; 15: 20 → 20; 17: 19 → 20; 18: 21 → 21; 19: 23 → 23; 20: 24 → 24; 22: 28 → 28; 23: 17 → 17;
24: 16 → 16; 25: 23 → 23; 26: 17 → 17; 27: 12 → 12. Chapter 17 +1: its last page was already full, and the approved
six-panel Fig. 17.6 is 1.6 in taller; eleven lines of the last practice item move to a new page.

## Files changed

`translations/de/src/`: ch14_01, ch14_04, ch15_03, ch15_03_solutions, ch17_01, ch17_02, ch18_01_practice, ch18_02,
ch18_02_practice, ch18_04, ch19_04, ch22_02, ch23_03, ch24_02, ch24_02_solutions, ch25_01, ch25_02, ch25_03, ch26_02,
ch27_01, ch27_02 (`.tex`); `translations/de/strings/`: ch17_02.py, ch18_02.py, ch20_03.py, ch26_01.py;
`translations/de/checks/v211_changes.md` (section appended); `work/v211/changelog/DE-C2.md`; this report. Build outputs
`translations/de/de_c2_{a,b,c}.*`, `build/html_de_c2_*` are untracked.

## For OS

1. Term choice: "effective-charge parameter" (Fig. 18.2, N16) → „Parameter der effektiven Ladung“ (not in the term
   base; „effektive Kernladung“ is the locked term for the physical quantity).
2. Fig. 17.6 panel title "3p_z, cut open" → „3p$_z$, geöffnet“, because „aufgeschnitten“ ran through the panel's z axis;
   alt text and text say „aufgeschnitten“, the caption „weggeschnitten“.
3. Chapter 17 is one page longer (19 → 20), from the taller figure; trimming eleven lines would mean cuts beyond the
   carry-over.
