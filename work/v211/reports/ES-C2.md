# ES-C2 report: English 2.1.1 carried into Spanish Chapters 9–13 (2026-11-25)

Agent ES-C2 (Claude Opus 5.5, `claude-opus-5-5`, high effort), brief `work/v211/carry_over.md`. Rows:
`work/v211/changelog/ES-C2.md`; details (English change, old → new): `translations/es/checks/v211_changes.md`,
section "Chapters 9–13 (ES-C2)". Nothing committed.

## Carried

**22 of 22** Chapter 9–13 rows of `work/v211/changelog/T2.md` (S04, S05, S06 ×3, S07, Eyring 11.1, N02 ×3, N01,
S08 ×2, S22, S09, Fig. 9.4 ×3, Eq. p. 178, Eq. 11.14), in 13 `.tex` files and one strings module. The S06 long
description of Fig. 10.1 (`s101-fig1-long`) is the only figure string (T2's list). Fig. 9.4 went into ES-A's new
caption sentences: *picaduras* → *ranuras (cortas)*; *surcos* stays for the continuous trenches. The two equation
layouts copy the English line breaks (the math is shared; no `\text{}` words). Counts per changed file, English
against Spanish (`\val`, `\SI`, `\label`, `\ref`, `\eqref`, `\term`, `\begin`, `\nonumber`, `\\`): all equal.

## Gates

| Job | Chapters | Gate |
| --- | --- | --- |
| es_v211c_9_10_11 | 9, 10, 11 | PASS (PDF/UA-2, axe 108 runs 0 violations, reflow FAIL 0 with the one OVERHANG already in ES-A's gate, numbers, labels 226/0 differ, 0 fallbacks, English left 0) |
| es_v211c_12_13 | 12, 13 | PASS (PDF/UA-2, axe 72 runs 0 violations, reflow FAIL 0 OVERHANG 0, numbers, labels 139/0 differ, 0 fallbacks, English left 0) |

0 overfull boxes in both print logs.

**Pages** (chapter body; before = ES-A's 2.1.1 builds `es_v211a_*`): 9: 17 → 17, 10: 29 → 29, 11: 20 → 21,
12: 13 → 13, 13: 23 → 23. Chapter 11: every label of the chapter keeps its page except P11.8 (64 → 65); the
chapter's text was already filled to the last line of p. 66, and the net six added lines (mostly the new Eyring
sentence of 11.1, plus N02) push the last six lines of R11 (Euler steps on the Lotka–Volterra cycle) onto a new
page 67. The English chapter kept its page count. Not tightened: the only freedom is the wording of the changed
passages, which cannot give back six lines.

## Files changed

`translations/es/src/`: ch09_01_practice.tex, ch09_02.tex, ch09_03.tex, ch09_03_practice.tex, ch10_01.tex,
ch10_05_solutions.tex, ch11_01.tex, ch11_02.tex, ch11_02_solutions.tex, ch11_03.tex, ch12_02.tex, ch13_01.tex,
ch13_02.tex; `translations/es/strings/ch10_01.py`; `translations/es/checks/v211_changes.md` (own section appended);
`work/v211/changelog/ES-C2.md`; this report. Line endings kept as in each file (ch09_03.tex is mixed CRLF/LF in git).

## For OS

- Chapter 11 is one page longer (above): six lines on a new page in the chapter build; the book build will show
  whether the book grows by a page.
- S08: Spanish 12.1 calls the flux *flujo*, the word 12.2 also uses for the total flow, so "not per unit area like a
  flux" became "no por unidad de área como una densidad de flujo" (the term base's other name for flux).
