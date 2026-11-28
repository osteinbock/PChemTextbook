# Fixes applied: German Chapter 21

Fixer: `translations/de/agents/fixer_de.md` (v2), Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22.
An earlier fixer run (Sonnet, stopped) had already edited the files; the chapter is not in git, so each flag
was checked against its Now/Proposed text in the files.

## Flags

| Flag | State found | Action |
| --- | --- | --- |
| L1 (a)(b)(c) | applied, exact | none |
| L2 | applied, exact | none |
| L3 | applied, exact (both sentences) | none |
| L4 | applied, exact | none |
| L5 | applied, exact | none |
| L6 | applied, exact | none |
| L7 | applied, exact (both places) | none |
| L8 | applied, exact | none |

## For OS items (provisional choice from the brief)

1. „Element" for a member of a group. The earlier run had replaced „Mitglied" by a plain string swap, which left
   wrong plurals: „Elementer" (5 times) and „Elementern" (1). Repaired to „Elemente"/„Elementen" in
   ch21_01.tex (Mathe-Hinweis, 4), ch21_02.tex (Klasse, 1) and ch21_02_solutions.tex (V21 classes, 1). It had
   also changed „Die beiden Mitglieder eines E-Paars" (ch21_02.tex, 21.2): these are the two functions of a
   degenerate pair, not members of a group, so „Mitglieder" is restored there.
2. Column heading „Linear, Rotationen": kept (the flag proposes none).

No figure strings changed.

## Build

`.\build_de.ps1 -Chapters 21 -Job de_ch21_fix2`, print and HTML, 12.9 min, exit 0.

- veraPDF: `PASS ...\de_ch21_fix2.pdf ua2`.
- English fallbacks: 0. Overfull boxes: 0. HTML German pass: 0 problems (LaTeXML MathParser warnings only).
- `collisions_de.py de_ch21_fix2.pdf`: 0 candidates. `numbers_de.py ch21`: 10 files, 0 with problems.
